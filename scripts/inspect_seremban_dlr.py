#!/usr/bin/env python3
import json
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
test_df = pd.read_csv(PROJECT_ROOT / "data/raw/Test.csv")

for cid in ["da77136c-4d3f-4da6-b09c-814a978e104e", "7ce43987-8af9-4a90-8ff8-32c2d3881caa"]:
    subset = test_df[test_df["Case_ID"] == cid]
    print(f"=== CASE: {cid} ({len(subset)} Qs) ===")
    for _, row in subset.iterrows():
        print(f"[{row['ID']}]")
        print(f"Q: {row['Question']}")
        print(f"Context: {row['Context']}")
        print(f"Sources: {row['Source_IDs']}")
        print("-" * 50)
