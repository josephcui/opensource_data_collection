#!/usr/bin/env python3
import json, os, glob, textwrap

DATA = os.path.join(os.path.dirname(__file__), "..", "data")

# 每个数据集提取 prompt 的字段优先级
PROMPT_FIELDS = ["question", "open_question", "proposition", "instruction",
                 "i18n_prompt", "question_title", "question_body", "evolved_user_prompt"]

def extract_prompt(row):
    # WildChat / M2Lingual conversation style
    if "conversation" in row and isinstance(row["conversation"], list):
        for m in row["conversation"]:
            if isinstance(m, dict) and m.get("role") == "user":
                return m.get("content", "")
    for f in PROMPT_FIELDS:
        if f in row and row[f]:
            return row[f]
    return json.dumps(row, ensure_ascii=False)[:400]

def short(s, n=280):
    s = str(s).replace("\n", " ").strip()
    return s[:n]

files = sorted(glob.glob(os.path.join(DATA, "*.json")))
for fp in files:
    try:
        d = json.load(open(fp, encoding="utf-8"))
    except Exception as e:
        print("SKIP", fp, e); continue
    rows = d.get("rows", d if isinstance(d, list) else [])
    print("\n" + "=" * 90)
    print(f"FILE: {os.path.basename(fp)}  | dataset={d.get('dataset')} config={d.get('config')} split={d.get('split')}")
    print(f"features={d.get('features')}")
    print("-" * 90)
    for i, r in enumerate(rows[:8]):
        p = extract_prompt(r)
        extra = ""
        for tag in ("complexityType", "category", "difficulty", "domain", "controversy", "language", "lang", "task", "dialect", "tags"):
            if tag in r and r[tag]:
                extra += f" [{tag}={short(r[tag],40)}]"
        print(f"  {i+1}.{extra}\n     {short(p)}")
