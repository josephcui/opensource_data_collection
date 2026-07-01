#!/usr/bin/env python3
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from sampler import sample

# (dataset, config, split, length, out_suffix)
TARGETS = [
    ("AmazonScience/mintaka", "ja", "test", 12, "ja"),
    ("AmazonScience/mintaka", "ar", "test", 12, "ar"),
    ("AmazonScience/mintaka", "fr", "test", 12, "fr"),
    ("AmazonScience/mintaka", "hi", "test", 12, "hi"),
    ("ServiceNow-AI/M2Lingual", "full_data", "train", 20, None),
    ("ScaleAI/MultiNRC", "default", "test", 16, None),
    ("zhuexe/fanoutqa", "default", "validation", 12, None),
    ("artillerywu/DeepResearch-9K", "default", "train", 14, None),
    ("mlfoundations-dev/stackexchange_philosophy", None, None, 12, None),
    ("ymoslem/Law-StackExchange", None, None, 12, None),
    ("barissozudogru/belnap-contested-questions", None, None, 16, None),
    ("APTO-001/japanese-reasoning-dataset-sample", None, None, 14, None),
    ("DeL-TaiseiOzaki/Tengentoppa-sft-reasoning-ja", None, None, 14, None),
    ("arbml/CIDAR", None, None, 16, None),
    ("QCRI/ArabicCulturalQA", None, None, 12, None),
]

results = []
for t in TARGETS:
    ds, cfg, spl, length, suffix = t
    try:
        # allow per-language output naming
        import sampler as S
        info = S.get_splits(ds)
        splits = info.get("splits", [])
        chosen = None
        for s in splits:
            if (cfg is None or s["config"] == cfg) and (spl is None or s["split"] == spl):
                chosen = s; break
        if chosen is None and splits:
            chosen = splits[0]
        data = S.get_rows(ds, chosen["config"], chosen["split"], 0, length)
        rows = [r["row"] for r in data.get("rows", [])]
        feats = [f["name"] for f in data.get("features", [])]
        safe = ds.replace("/", "__")
        if suffix:
            safe += "__" + suffix
        path = os.path.join(S.OUT, f"{safe}.json")
        import json
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"dataset": ds, "config": chosen["config"], "split": chosen["split"],
                       "num_configs_splits": len(splits), "features": feats, "rows": rows},
                      f, ensure_ascii=False, indent=2)
        print(f"[ok] {ds} ({chosen['config']}/{chosen['split']}) rows={len(rows)} feats={feats}")
        results.append((ds, "ok", len(rows)))
    except Exception as e:
        print(f"[FAIL] {ds}: {e}")
        results.append((ds, "fail", str(e)))

print("\n=== SUMMARY ===")
for r in results:
    print(r)
