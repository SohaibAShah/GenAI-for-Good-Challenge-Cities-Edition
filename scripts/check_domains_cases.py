import pandas as pd
import json

df = pd.read_csv('Test.csv')
print(f"Total rows: {len(df)}")
print(f"Total unique cases: {df['Case_ID'].nunique()}")

for domain in df['Domain'].unique():
    sub = df[df['Domain'] == domain]
    cases = sub['Case_ID'].unique()
    print(f"\nDomain: {domain} ({len(cases)} cases, {len(sub)} questions)")
    case_counts = sub['Case_ID'].value_counts()
    print(f"  Cases with 3 Qs: {(case_counts == 3).sum()}")
    print(f"  Cases with 4 Qs: {(case_counts == 4).sum()}")
    print(f"  Cases with 5 Qs: {(case_counts == 5).sum()}")
    print(f"  Cases with >5 Qs: {(case_counts > 5).sum()}")
