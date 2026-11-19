#!/usr/bin/env python3
import json
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
test_df = pd.read_csv(PROJECT_ROOT / "data/raw/Test.csv")

cases = [
    "0a46a3d2-2b58-4fa2-9002-bd100e0d741b",
    "esplanades-units-and-levels",
    "d0d77e7a-bfff-4de6-87ad-bfad287dd04a",
    "vehicle-rules-and-through-services"
]

for cid in cases:
    subset = test_df[test_df["Case_ID"] == cid]
    print(f"\n==================== CASE: {cid} ({len(subset)} Qs) ====================")
    for _, row in subset.iterrows():
        print(f"[{row['ID']}]")
        print(f"Q: {row['Question']}")
        print(f"Context: {row['Context']}")
        print(f"Sources: {row['Source_IDs']}")
        print("-" * 50)
