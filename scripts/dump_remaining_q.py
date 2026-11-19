import pandas as pd

test_df = pd.read_csv("Test.csv")

cases = [
    "3633bca5-bcc8-4252-b071-993dc3dcb7fd",
    "b73c4628-d558-4232-ab45-18992df29c70",
    "e25b75d6-3ba6-414d-bc03-38a5e128a019",
    "c2a195aa-3292-4ec4-a9d9-62316c17fc6b",
    "c9cf3f62-e562-4130-8335-46767d176646",
    "edb0c308-25a6-4c2c-a3bf-22a0c38359bb"
]

for cid in cases:
    sub = test_df[test_df["Case_ID"] == cid]
    print("=" * 60)
    print(f"CASE {cid} ({sub['Domain'].iloc[0]}): {len(sub)} questions")
    print(f"Context: {sub['Context'].iloc[0]}")
    for _, row in sub.iterrows():
        print(f"\n[QID: {row.ID}]")
        print(row.Question)
