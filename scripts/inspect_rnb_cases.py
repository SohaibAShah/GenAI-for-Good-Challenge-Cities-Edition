#!/usr/bin/env python3
import json
import pandas as pd
from pathlib import Path

test_df = pd.read_csv("data/raw/Test.csv")
rnb_cases = [c for c in test_df["Case_ID"].unique() if "rnb" in str(c).lower()]
print(f"Found {len(rnb_cases)} RNB cases: {rnb_cases}")

sm = pd.read_csv("SourceManifest.csv")

for cid in rnb_cases:
    subset = test_df[test_df["Case_ID"] == cid]
    print(f"\n==================== CASE: {cid} ({len(subset)} Qs) ====================")
    for _, row in subset.iterrows():
        sids = json.loads(row["Source_IDs"])
        print(f"[{row['ID']}]")
        print(f"Q: {row['Question']}")
        print(f"Context: {row['Context']}")
        print(f"Sources: {sids}")
        for s in sids:
            r = sm[sm['Source_ID'] == s]
            if len(r) > 0:
                print(f"   {s} -> {r['File'].iloc[0]} ({r['Original_File'].iloc[0]})")
        print("-" * 50)
