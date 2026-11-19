#!/usr/bin/env python3
import json
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
test_df = pd.read_csv(PROJECT_ROOT / "data/raw/Test.csv")
manifest = pd.read_csv(PROJECT_ROOT / "data/raw/SourceManifest.csv")
src_by_id = manifest.set_index("Source_ID").to_dict("index")

# Map file extensions
extensions = {}
for idx, row in test_df.iterrows():
    sids = json.loads(row["Source_IDs"])
    exts = set()
    for sid in sids:
        if sid in src_by_id:
            ext = Path(src_by_id[sid]["Original_File"]).suffix.lower()
            exts.add(ext)
    for e in exts:
        extensions[e] = extensions.get(e, 0) + 1

print("Source extension frequencies across 600 questions:")
for k, v in sorted(extensions.items(), key=lambda x: x[1], reverse=True):
    print(f"  {k:12s}: {v:3d} questions")

# Check questions by case
print("\nTop 15 Cases by question count:")
case_counts = test_df["Case_ID"].value_counts().head(15)
for cid, cnt in case_counts.items():
    sample = test_df[test_df["Case_ID"] == cid].iloc[0]
    sids = json.loads(sample["Source_IDs"])
    files = [src_by_id.get(s, {}).get("Original_File", "") for s in sids]
    print(f"\nCase: {cid} ({cnt} questions, Domain: {sample['Domain']})")
    print(f"  Files: {files[:4]}")
    print(f"  Sample Q: {sample['Question'][:90]}...")
