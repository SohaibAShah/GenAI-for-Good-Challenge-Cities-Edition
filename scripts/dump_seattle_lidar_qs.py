import pandas as pd

test = pd.read_csv("Test.csv")
lidar_cases = [
    "quality-filter",
    "records-and-classification",
    "returns-and-density",
    "teaching-grid-masks",
    "units-and-provenance"
]

sub = test[test["Case_ID"].isin(lidar_cases)]
for cid in lidar_cases:
    group = sub[sub["Case_ID"] == cid]
    print(f"\n=======================================================")
    print(f"CASE: {cid} ({len(group)} Qs)")
    for idx, row in group.iterrows():
        print(f"[{row['ID']}] Q: {row['Question']}")
        print(f"Context: {row['Context']}")
