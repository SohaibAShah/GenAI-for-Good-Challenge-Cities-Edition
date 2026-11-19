import pandas as pd

test = pd.read_csv("Test.csv")
ubs_cases = [
    "cohorts-and-comparison-scope",
    "component-and-factor-reconciliation",
    "coverage-and-identity",
    "dictionary-and-dimensional-checks",
    "hypothetical-services-and-unit-conversion",
    "shortlisting-and-precision"
]

sub = test[test["Case_ID"].isin(ubs_cases)]
for cid in ubs_cases:
    group = sub[sub["Case_ID"] == cid]
    print(f"\n=======================================================")
    print(f"CASE: {cid} ({len(group)} Qs)")
    for idx, row in group.iterrows():
        print(f"[{row['ID']}] Q: {row['Question']}")
        print(f"Context: {row['Context']}")
