#!/usr/bin/env python3
"""通过 HuggingFace datasets-server REST API 抽样数据集到本地。

用法: python3 sampler.py <dataset> [config] [split] [length]
不带参数则跑内置目标清单。
"""
import json
import sys
import time
import urllib.parse
import urllib.request
import os

BASE = "https://datasets-server.huggingface.co"
OUT = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(OUT, exist_ok=True)


def _get(url, tries=4):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "sampler/1.0"})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)
        except Exception as e:  # noqa
            last = e
            time.sleep(2 * (i + 1))
    raise last


def get_splits(dataset):
    url = f"{BASE}/splits?dataset={urllib.parse.quote(dataset)}"
    return _get(url)


def get_rows(dataset, config, split, offset=0, length=10):
    url = (
        f"{BASE}/rows?dataset={urllib.parse.quote(dataset)}"
        f"&config={urllib.parse.quote(config)}&split={urllib.parse.quote(split)}"
        f"&offset={offset}&length={length}"
    )
    return _get(url)


def sample(dataset, config=None, split=None, length=12, offset=0):
    info = get_splits(dataset)
    splits = info.get("splits", [])
    if not splits:
        print(f"[!] no splits for {dataset}")
        return None
    chosen = None
    for s in splits:
        if (config is None or s["config"] == config) and (split is None or s["split"] == split):
            chosen = s
            break
    if chosen is None:
        chosen = splits[0]
    data = get_rows(dataset, chosen["config"], chosen["split"], offset=offset, length=length)
    rows = [r["row"] for r in data.get("rows", [])]
    features = [f["name"] for f in data.get("features", [])]
    safe = dataset.replace("/", "__")
    path = os.path.join(OUT, f"{safe}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "dataset": dataset,
                "config": chosen["config"],
                "split": chosen["split"],
                "num_configs_splits": len(splits),
                "all_splits": splits,
                "features": features,
                "rows": rows,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )
    print(f"[ok] {dataset} -> {path}  (config={chosen['config']} split={chosen['split']} rows={len(rows)} features={features})")
    return path


if __name__ == "__main__":
    if len(sys.argv) > 1:
        ds = sys.argv[1]
        cfg = sys.argv[2] if len(sys.argv) > 2 else None
        spl = sys.argv[3] if len(sys.argv) > 3 else None
        length = int(sys.argv[4]) if len(sys.argv) > 4 else 12
        sample(ds, cfg, spl, length)
