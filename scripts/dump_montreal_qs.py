import pandas as pd

test = pd.read_csv("Test.csv")
montreal_cases = [
    "consolidated-inventory-quality",
    "coverage-and-conflicting-documents",
    "dictionary-and-meaning",
    "measurement-history-and-identity",
    "montreal-nord-native-schema"
]

sub = test[test["Case_ID"].isin(montreal_cases)]
for cid in montreal_cases:
    group = sub[sub["Case_ID"] == cid]
    print(f"\n=======================================================")
    print(f"CASE: {cid} ({len(group)} Qs)")
    for idx, row in group.iterrows():
        print(f"[{row['ID']}] Q: {row['Question']}")
        print(f"Context: {row['Context']}")
