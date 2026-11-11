#!/usr/bin/env python3
import json
import pandas as pd
from pathlib import Path

test = pd.read_csv("/home/syed/PhD/Zindigi_Cities/data/raw/Test.csv")
print(f"Total Test rows: {len(test)}")
print("\nDomain counts:")
print(test['Domain'].value_counts())

print(f"\nUnique Case_IDs: {test['Case_ID'].nunique()}")
print("Questions per Case_ID:")
print(test['Case_ID'].value_counts())

# Distribution of number of Source_IDs per question
test['num_sources'] = test['Source_IDs'].apply(lambda s: len(json.loads(s)))
print("\nSource_IDs count per question:")
print(test['num_sources'].describe())

# Check sample questions across domains
for domain in test['Domain'].unique():
    print("=" * 80)
    print(f"Domain: {domain}")
    sub = test[test['Domain'] == domain].head(2)
    for _, row in sub.iterrows():
        print(f"\nID: {row['ID']} (Case: {row['Case_ID']})")
        print(f"Q: {row['Question']}")
        print(f"Context: {row['Context']}")
        print(f"Sources: {row['Source_IDs']}")
