import pandas as pd
import json

train = pd.read_csv('Train.csv')
for i, row in train.head(6).iterrows():
    print(f"=== QID: {row['ID']} ({row['Domain']}) ===")
    print(f"Question: {row['Question']}")
    print(f"Answer: {row['Answer']}")
    print(f"Evidence: {json.loads(row['Evidence'])}")
    print("-" * 50)
