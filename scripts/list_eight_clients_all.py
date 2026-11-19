import pandas as pd

test = pd.read_csv("Test.csv")
eight_cases = [
    "clock-changes-and-source-conflicts",
    "comparisons-and-constrained-choice",
    "coverage-and-date-labels",
    "import-and-physical-quantities",
    "portfolio-and-planning-scenarios",
    "zeros-and-observation-limits"
]

sub = test[test["Case_ID"].isin(eight_cases)]
for cid in eight_cases:
    group = sub[sub["Case_ID"] == cid]
    print(f"\n=======================================================")
    print(f"CASE: {cid} ({len(group)} Qs)")
    for idx, row in group.iterrows():
        print(f"[{row['ID']}] Q: {row['Question']}")
