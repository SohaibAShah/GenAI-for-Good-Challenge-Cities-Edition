#!/usr/bin/env python3
import json
import pandas as pd

test_df = pd.read_csv("data/raw/Test.csv")
sm = pd.read_csv("SourceManifest.csv")

cases = [
    "d0d77e7a-bfff-4de6-87ad-bfad287dd04a",
    "berlin-decisions-and-documentation",
    "native-coding-and-denominators",
    "614abd90-aa8a-4281-bfd0-abd039650ce5",
    "1c20a970-8f6c-4413-b965-4875acca0d1e"
]

for cid in cases:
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
