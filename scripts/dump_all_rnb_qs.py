#!/usr/bin/env python3
import json
import pandas as pd

test_df = pd.read_csv("data/raw/Test.csv")
rnb_cases = [c for c in test_df["Case_ID"].unique() if "rnb" in str(c).lower()]

for cid in rnb_cases:
    subset = test_df[test_df["Case_ID"] == cid]
    print(f"\n==================== CASE: {cid} ({len(subset)} Qs) ====================")
    for _, row in subset.iterrows():
        print(f"[{row['ID']}]")
        print(f"Q: {row['Question']}")
