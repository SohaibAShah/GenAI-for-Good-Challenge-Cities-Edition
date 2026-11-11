#!/usr/bin/env python3
import json
import pandas as pd
from pathlib import Path

train = pd.read_csv("/home/syed/PhD/Zindigi_Cities/data/raw/Train.csv")
print(f"Total Train rows: {len(train)}")

for idx, row in train.iterrows():
    print("=" * 80)
    print(f"[{idx+1}/9] ID: {row['ID']} | Case: {row['Case_ID']} | Domain: {row['Domain']}")
    print(f"Question: {row['Question']}")
    print(f"Context: {row['Context']}")
    print(f"Source_IDs: {row['Source_IDs']}")
    print(f"\nAnswer:\n{row['Answer']}")
    print(f"\nEvidence:\n{row['Evidence']}")
