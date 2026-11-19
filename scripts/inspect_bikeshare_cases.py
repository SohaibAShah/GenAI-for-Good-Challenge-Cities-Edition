import pandas as pd
import json

df = pd.read_csv('Test.csv')
bikeshare_cases = [
    'coverage-and-keys',
    'documentation-and-weather',
    'incomplete-hours-and-denominators',
    'planning-and-evidence-limits',
    'rental-accounting',
    'workdays-and-demand-profiles'
]

print("=== UCI Bikeshare Cases ===")
for cid in bikeshare_cases:
    sub = df[df['Case_ID'] == cid]
    print(f"\n==================== CASE: {cid} ({len(sub)} Qs) ====================")
    print(f"Context: {sub.iloc[0]['Context'][:160]}...")
    for idx, row in sub.iterrows():
        print(f"[{row['ID']}]")
        print(f"  Q: {row['Question']}")
