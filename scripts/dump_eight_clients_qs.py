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
print(f"Total rows: {len(sub)}")
for cid, group in sub.groupby("Case_ID"):
    print(f"\n==========================================")
    print(f"CASE: {cid} ({len(group)} Qs)")
    for _, row in group.iterrows():
        print(f"\n--- QID: {row['ID']} ---")
        print(f"Context: {row['Context']}")
        print(f"Question: {row['Question']}")
