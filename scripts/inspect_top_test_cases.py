#!/usr/bin/env python3
import json
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
test_df = pd.read_csv(PROJECT_ROOT / "data/raw/Test.csv")
cat = pd.read_csv(PROJECT_ROOT / "logs/cases_catalog.csv")

for idx, r in cat.head(10).iterrows():
    cid = r["Case_ID"]
    sub = test_df[test_df["Case_ID"] == cid]
    print("=" * 80)
    print(f"CASE {idx+1}: {cid} ({len(sub)} questions, Domain: {r['Domain']})")
    print(f"Files: {r['Files']}")
    for q_i, (_, q_row) in enumerate(sub.iterrows()):
        print(f"  Q{q_i+1} [{q_row['ID']}]: {q_row['Question']}")
        print(f"     Context: {q_row['Context'][:120]}...")
