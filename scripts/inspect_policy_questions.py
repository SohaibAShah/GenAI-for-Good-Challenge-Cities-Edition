import pandas as pd
import json

test_df = pd.read_csv("Test.csv")

cases = [
    "6da27d4d-e23c-4323-affe-d6e07c2d608e",
    "0f39dd6d-b98a-40d2-aaf3-1ae5009544cc",
    "1cfaae85-4477-4f27-9756-352031299d17",
    "bf457b93-6f66-41c8-abbd-13347bc9403a",
    "022ce3aa-9c31-462f-8a23-285138f4a25e",
    "0230134a-6692-4816-acb9-7d1e6c92df94"
]

for cid in cases:
    sub = test_df[test_df["Case_ID"] == cid]
    print("=" * 60)
    print(f"CASE {cid} ({sub['Domain'].iloc[0]}): {len(sub)} questions")
    print(f"Context: {sub['Context'].iloc[0]}")
    for _, row in sub.iterrows():
        print(f"\n[QID: {row.ID}]")
        print(row.Question)
