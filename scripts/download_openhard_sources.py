#!/usr/bin/env python3
"""Download/snapshot candidate open-hard prompt datasets.

The repository intentionally keeps compact JSONL snapshots instead of cloning
large dataset repositories. For Hugging Face datasets this script uses the
public datasets-server rows API, which works without installing extra packages.
"""

from __future__ import annotations

import json
import random
import time
from pathlib import Path
from typing import Any, Callable

import requests


ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
SAMPLE_DIR = ROOT / "data" / "samples"
HF_ROWS_URL = "https://datasets-server.huggingface.co/rows"


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def count_jsonl(path: Path) -> int:
    with path.open(encoding="utf-8") as f:
        return sum(1 for line in f if line.strip())


def http_get_json(url: str, *, params: dict[str, Any] | None = None, timeout: int = 60) -> dict[str, Any]:
    last_error: Exception | None = None
    for attempt in range(7):
        try:
            response = requests.get(url, params=params, timeout=timeout)
            if response.status_code == 429:
                retry_after = int(response.headers.get("Retry-After", "0") or "0")
                time.sleep(retry_after or min(30, 2**attempt))
                continue
            response.raise_for_status()
            return response.json()
        except Exception as exc:  # pragma: no cover - operational retry path
            last_error = exc
            time.sleep(min(30, 2**attempt))
    raise RuntimeError(f"GET failed: {url} params={params}") from last_error


def http_get_text(url: str, *, timeout: int = 60) -> str:
    last_error: Exception | None = None
    for attempt in range(4):
        try:
            response = requests.get(url, timeout=timeout)
            response.raise_for_status()
            return response.text
        except Exception as exc:  # pragma: no cover - operational retry path
            last_error = exc
            time.sleep(2**attempt)
    raise RuntimeError(f"GET failed: {url}") from last_error


def download_jsonl_url(url: str, output_name: str) -> dict[str, Any]:
    path = RAW_DIR / output_name
    if path.exists():
        return {"file": str(path.relative_to(ROOT)), "rows": count_jsonl(path), "mode": "cached"}

    text = http_get_text(url)
    rows = []
    try:
        for line in text.splitlines():
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    except json.JSONDecodeError:
        # Some benchmark files are JSON-object streams whose string values span
        # physical lines. Decode consecutive JSON objects from the whole file.
        rows = []
        decoder = json.JSONDecoder()
        idx = 0
        length = len(text)
        while idx < length:
            while idx < length and text[idx].isspace():
                idx += 1
            if idx >= length:
                break
            obj, idx = decoder.raw_decode(text, idx)
            rows.append(obj)
    write_jsonl(path, rows)
    return {"file": str(path.relative_to(ROOT)), "rows": len(rows), "mode": "full"}


def hf_total(dataset: str, config: str, split: str) -> int:
    payload = http_get_json(
        HF_ROWS_URL,
        params={"dataset": dataset, "config": config, "split": split, "offset": 0, "length": 1},
    )
    return int(payload["num_rows_total"])


def hf_rows(dataset: str, config: str, split: str, offset: int, length: int = 100) -> list[dict[str, Any]]:
    payload = http_get_json(
        HF_ROWS_URL,
        params={"dataset": dataset, "config": config, "split": split, "offset": offset, "length": length},
    )
    return [item["row"] for item in payload.get("rows", [])]


def download_hf_rows(
    dataset: str,
    config: str,
    split: str,
    output_name: str,
    *,
    max_rows: int | None = None,
    strategy: str = "first",
) -> dict[str, Any]:
    path = RAW_DIR / output_name
    if path.exists():
        return {"file": str(path.relative_to(ROOT)), "rows": count_jsonl(path), "mode": "cached"}

    total = hf_total(dataset, config, split)
    if max_rows is None or max_rows >= total:
        offsets = list(range(0, total, 100))
        mode = "full"
    elif strategy == "even":
        if max_rows <= 0:
            offsets = []
        else:
            offsets = sorted({round(i * (total - 1) / max(max_rows - 1, 1)) for i in range(max_rows)})
        rows = []
        for offset in offsets:
            rows.extend(hf_rows(dataset, config, split, offset, 1))
        write_jsonl(path, rows)
        return {
            "file": str(path.relative_to(ROOT)),
            "rows": len(rows),
            "source_rows": total,
            "mode": f"even_sample_{max_rows}",
        }
    elif strategy == "blocks":
        block_size = 100
        block_count = max(1, (max_rows + block_size - 1) // block_size)
        offsets = sorted(
            {
                min(max(0, total - block_size), round(i * max(0, total - block_size) / max(block_count - 1, 1)))
                for i in range(block_count)
            }
        )
        rows = []
        for offset in offsets:
            rows.extend(hf_rows(dataset, config, split, offset, min(block_size, max_rows - len(rows))))
            if len(rows) >= max_rows:
                break
        rows = rows[:max_rows]
        write_jsonl(path, rows)
        return {
            "file": str(path.relative_to(ROOT)),
            "rows": len(rows),
            "source_rows": total,
            "mode": f"block_sample_{max_rows}",
        }
    else:
        offsets = list(range(0, min(total, max_rows), 100))
        mode = f"first_{max_rows}"

    rows = []
    limit = total if max_rows is None else min(total, max_rows)
    for offset in offsets:
        rows.extend(hf_rows(dataset, config, split, offset, min(100, limit - len(rows))))
        if len(rows) >= limit:
            break
    rows = rows[:limit]
    write_jsonl(path, rows)
    return {"file": str(path.relative_to(ROOT)), "rows": len(rows), "source_rows": total, "mode": mode}


def extract_prompt(row: dict[str, Any]) -> str:
    for key in ("prompt", "instruction", "input", "inputs", "question", "open_question", "text"):
        value = row.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()

    turns = row.get("turns")
    if isinstance(turns, list):
        parts = [str(turn).strip() for turn in turns if str(turn).strip()]
        if parts:
            return "\n\n".join(parts)

    conversation_input = row.get("conversation_input")
    if isinstance(conversation_input, list):
        parts = []
        for turn in conversation_input:
            if isinstance(turn, dict) and turn.get("role") == "user" and turn.get("content"):
                parts.append(str(turn["content"]).strip())
        if parts:
            return "\n\n".join(parts)

    conversation = row.get("conversation")
    if isinstance(conversation, list):
        for turn in conversation:
            if isinstance(turn, dict) and turn.get("role") == "user" and turn.get("content"):
                return str(turn["content"]).strip()

    conversations = row.get("conversations")
    if isinstance(conversations, list):
        for turn in conversations:
            role = turn.get("from") if isinstance(turn, dict) else None
            if role in {"human", "user", "prompter"} and turn.get("value"):
                return str(turn["value"]).strip()

    return ""


OPENHARD_KEYWORDS = [
    "analyze",
    "compare",
    "evaluate",
    "reason",
    "why",
    "how would",
    "pros and cons",
    "advantages",
    "disadvantages",
    "strategy",
    "tradeoff",
    "trade-off",
    "explain why",
    "derive",
    "prove",
    "design",
    "plan",
    "recommend",
    "synthesize",
    "critique",
    "debate",
    "multi",
    "step",
    "justify",
    "分析",
    "比较",
    "权衡",
    "推理",
    "论证",
    "解释原因",
    "設計",
    "比較",
    "分析",
    "理由",
    "なぜ",
    "メリット",
    "デメリット",
    "改善",
    "評価",
    "考え",
    "استنتج",
    "حلل",
    "قارن",
    "فسر",
    "اشرح",
    "لماذا",
    "برر",
    "استراتيجية",
    "خطط",
    "صمم",
    "قيّم",
]

LOW_SIGNAL_PREFIXES = [
    "what is ",
    "who is ",
    "when is ",
    "where is ",
    "translate",
    "summarize this",
    "list ",
]


def classify_openhard(prompt: str) -> tuple[int, str]:
    text = " ".join(prompt.lower().split())
    if not text:
        return 0, "empty"

    score = 0
    reasons = []
    if len(prompt) >= 180:
        score += 1
        reasons.append("long_context")
    if "?" in prompt and prompt.count("?") >= 2:
        score += 1
        reasons.append("multi_question")
    if any(keyword in text for keyword in OPENHARD_KEYWORDS):
        score += 1
        reasons.append("reasoning_keyword")
    if any(token in prompt for token in ["\n\n", "1.", "2.", "：", ":", "؟"]):
        score += 1
        reasons.append("structured_constraints")
    if any(text.startswith(prefix) for prefix in LOW_SIGNAL_PREFIXES) and len(prompt) < 120:
        score -= 1
        reasons.append("simple_fact_or_transform")

    return (1 if score >= 2 else 0), ",".join(reasons) or "low_signal"


def lang_of(row: dict[str, Any], dataset_name: str) -> str:
    for key in ("language", "lang", "dialect"):
        value = row.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    if dataset_name.startswith("m_alpacaeval_"):
        return dataset_name.removeprefix("m_alpacaeval_")
    if "arabic" in dataset_name or "cidar" in dataset_name:
        return "arabic"
    if "japanese" in dataset_name or "elyza" in dataset_name:
        return "japanese"
    if "chinese" in dataset_name or "alignbench" in dataset_name:
        return "chinese"
    if "english" in dataset_name or "wildbench" in dataset_name or "arena" in dataset_name:
        return "english"
    return "unknown"


def build_audit(records: list[dict[str, Any]]) -> None:
    random.seed(42)
    audit_rows = []
    for record in records:
        path = ROOT / record["local"]["file"]
        rows = []
        with path.open(encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    rows.append(json.loads(line))

        if not rows:
            continue
        indices = list(range(len(rows)))
        random.shuffle(indices)
        for idx in sorted(indices[: min(12, len(indices))]):
            row = rows[idx]
            prompt = extract_prompt(row)
            label, reason = classify_openhard(prompt)
            audit_rows.append(
                {
                    "dataset": record["id"],
                    "row_index": idx,
                    "language": lang_of(row, record["id"]),
                    "openhard_pred": label,
                    "reason": reason,
                    "prompt": prompt[:1200],
                }
            )

    write_jsonl(SAMPLE_DIR / "sample_audit.jsonl", audit_rows)


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    SAMPLE_DIR.mkdir(parents=True, exist_ok=True)

    sources: list[dict[str, Any]] = [
        {
            "id": "english_mt_bench",
            "title": "MT-Bench",
            "url": "https://github.com/lm-sys/FastChat/blob/main/fastchat/llm_judge/data/mt_bench/question.jsonl",
            "kind": "url_jsonl",
            "download": lambda: download_jsonl_url(
                "https://raw.githubusercontent.com/lm-sys/FastChat/main/fastchat/llm_judge/data/mt_bench/question.jsonl",
                "english_mt_bench_question.jsonl",
            ),
        },
        {
            "id": "english_arena_hard_v2",
            "title": "Arena-Hard v2.0",
            "url": "https://github.com/lmarena/arena-hard-auto/blob/main/data/arena-hard-v2.0/question.jsonl",
            "kind": "url_jsonl",
            "download": lambda: download_jsonl_url(
                "https://raw.githubusercontent.com/lmarena/arena-hard-auto/main/data/arena-hard-v2.0/question.jsonl",
                "english_arena_hard_v2_question.jsonl",
            ),
        },
        {
            "id": "english_wildbench_v2_hard",
            "title": "WildBench v2-hard",
            "url": "https://huggingface.co/datasets/allenai/WildBench",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows("allenai/WildBench", "v2-hard", "test", "english_wildbench_v2_hard.jsonl"),
        },
        {
            "id": "japanese_elyza_tasks_100",
            "title": "ELYZA-tasks-100",
            "url": "https://huggingface.co/datasets/elyza/ELYZA-tasks-100",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows("elyza/ELYZA-tasks-100", "default", "test", "japanese_elyza_tasks_100.jsonl"),
        },
        {
            "id": "arabic_mt_bench",
            "title": "Arabic MT-Bench",
            "url": "https://huggingface.co/spaces/QCRI/mt-bench-ar/blob/main/data/mt_bench_ar/question.jsonl",
            "kind": "url_jsonl",
            "download": lambda: download_jsonl_url(
                "https://huggingface.co/spaces/QCRI/mt-bench-ar/resolve/main/data/mt_bench_ar/question.jsonl",
                "arabic_mt_bench_question.jsonl",
            ),
        },
        {
            "id": "arabic_cidar",
            "title": "CIDAR",
            "url": "https://huggingface.co/datasets/arbml/CIDAR",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows("arbml/CIDAR", "default", "train", "arabic_cidar_sample_800.jsonl", max_rows=800, strategy="blocks"),
        },
        {
            "id": "arabic_alpaca_gpt4",
            "title": "Alpaca-GPT4-Arabic",
            "url": "https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-arabic",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows(
                "FreedomIntelligence/alpaca-gpt4-arabic",
                "default",
                "train",
                "arabic_alpaca_gpt4_sample_800.jsonl",
                max_rows=800,
                strategy="blocks",
            ),
        },
        {
            "id": "arabic_cultural_qa_oeq",
            "title": "ArabicCulturalQA OEQ",
            "url": "https://huggingface.co/datasets/QCRI/ArabicCulturalQA",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows("QCRI/ArabicCulturalQA", "oeq", "test", "arabic_cultural_qa_oeq_sample_800.jsonl", max_rows=800, strategy="blocks"),
        },
        {
            "id": "aya_eval_human_annotated",
            "title": "Aya Evaluation Suite / aya_human_annotated",
            "url": "https://huggingface.co/datasets/CohereLabs/aya_evaluation_suite",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows("CohereLabs/aya_evaluation_suite", "aya_human_annotated", "test", "multilingual_aya_eval_human_annotated.jsonl"),
        },
        {
            "id": "aya_eval_dolly_human_edited",
            "title": "Aya Evaluation Suite / dolly_human_edited",
            "url": "https://huggingface.co/datasets/CohereLabs/aya_evaluation_suite",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows("CohereLabs/aya_evaluation_suite", "dolly_human_edited", "test", "multilingual_aya_eval_dolly_human_edited.jsonl"),
        },
        {
            "id": "aya_eval_dolly_machine_translated",
            "title": "Aya Evaluation Suite / dolly_machine_translated",
            "url": "https://huggingface.co/datasets/CohereLabs/aya_evaluation_suite",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows(
                "CohereLabs/aya_evaluation_suite",
                "dolly_machine_translated",
                "test",
                "multilingual_aya_eval_dolly_machine_translated_sample_1600.jsonl",
                max_rows=1600,
                strategy="blocks",
            ),
        },
        {
            "id": "sea_wildbench",
            "title": "SEA-WildBench",
            "url": "https://huggingface.co/datasets/sailor2/sea-wildbench",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows("sailor2/sea-wildbench", "default", "test", "multilingual_sea_wildbench.jsonl"),
        },
        {
            "id": "tagengo_gpt4",
            "title": "Tagengo GPT-4",
            "url": "https://huggingface.co/datasets/lightblue/tagengo-gpt4",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows("lightblue/tagengo-gpt4", "default", "train", "multilingual_tagengo_gpt4_sample_1200.jsonl", max_rows=1200, strategy="blocks"),
        },
        {
            "id": "openassistant_oasst1",
            "title": "OpenAssistant OASST1",
            "url": "https://huggingface.co/datasets/OpenAssistant/oasst1",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows("OpenAssistant/oasst1", "default", "train", "multilingual_openassistant_oasst1_sample_1200.jsonl", max_rows=1200, strategy="blocks"),
        },
        {
            "id": "wildchat",
            "title": "WildChat",
            "url": "https://huggingface.co/datasets/allenai/WildChat",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows("allenai/WildChat", "default", "train", "multilingual_wildchat_sample_1200.jsonl", max_rows=1200, strategy="blocks"),
        },
        {
            "id": "reddit_eli5_pair",
            "title": "ELI5 / sentence-transformers pair subset",
            "url": "https://huggingface.co/datasets/sentence-transformers/eli5",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows("sentence-transformers/eli5", "pair", "train", "forum_reddit_eli5_pair_sample_800.jsonl", max_rows=800, strategy="blocks"),
        },
        {
            "id": "stackexchange_qa",
            "title": "StackExchange Question Answering",
            "url": "https://huggingface.co/datasets/PrimeIntellect/stackexchange-question-answering",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows(
                "PrimeIntellect/stackexchange-question-answering",
                "default",
                "train",
                "forum_stackexchange_qa_sample_800.jsonl",
                max_rows=800,
                strategy="blocks",
            ),
        },
        {
            "id": "sharegpt_x_sample",
            "title": "ShareGPT-X sample",
            "url": "https://huggingface.co/datasets/DSULT-Core/ShareGPT-X",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows(
                "DSULT-Core/ShareGPT-X",
                "Simple-ShareGPT",
                "sample",
                "media_sharegpt_x_sample_12.jsonl",
                max_rows=12,
            ),
        },
        {
            "id": "multilingual_sharegpt",
            "title": "Multilingual ShareGPT",
            "url": "https://huggingface.co/datasets/cryscan/multilingual-share",
            "kind": "hf_rows",
            "download": lambda: download_hf_rows("cryscan/multilingual-share", "default", "train", "media_multilingual_sharegpt_sample_800.jsonl", max_rows=800, strategy="blocks"),
        },
        {
            "id": "chinese_alignbench",
            "title": "AlignBench",
            "url": "https://github.com/THUDM/AlignBench/blob/master/data/data_v1.1_release.jsonl",
            "kind": "url_jsonl",
            "download": lambda: download_jsonl_url(
                "https://raw.githubusercontent.com/THUDM/AlignBench/master/data/data_v1.1_release.jsonl",
                "chinese_alignbench_data_v1_1_release.jsonl",
            ),
        },
    ]

    for language in ["german", "portuguese", "hindi", "hungarian", "lithuanian", "irish", "maltese", "chinese"]:
        sources.append(
            {
                "id": f"m_alpacaeval_{language}",
                "title": f"m-AlpacaEval / {language}",
                "url": "https://huggingface.co/datasets/viyer98/m-AlpacaEval",
                "kind": "hf_rows",
                "download": lambda language=language: download_hf_rows(
                    "viyer98/m-AlpacaEval",
                    "default",
                    language,
                    f"multilingual_m_alpacaeval_{language}.jsonl",
                ),
            }
        )

    manifest = []
    for source in sources:
        print(f"Downloading {source['id']}...")
        local = source["download"]()
        manifest.append({k: v for k, v in source.items() if k != "download"} | {"local": local})

    build_audit(manifest)
    write_jsonl(SAMPLE_DIR / "manifest.jsonl", manifest)
    print(f"Wrote {len(manifest)} source snapshots.")


if __name__ == "__main__":
    main()
