import pandas as pd
import json

df = pd.read_csv('Test.csv')
target_cases = [
    'd0d77e7a-bfff-4de6-87ad-bfad287dd04a',
    'berlin-decisions-and-documentation',
    '614abd90-aa8a-4281-bfd0-abd039650ce5',
    'native-coding-and-denominators',
    '1c20a970-8f6c-4413-b965-4875acca0d1e'
]

for cid in target_cases:
    sub = df[df['Case_ID'] == cid]
    print(f'=== CASE: {cid} ({len(sub)} Qs) ===')
    sids = json.loads(sub.iloc[0]['Source_IDs'])
    print(f'Source IDs: {sids}')
    print(f'Context: {sub.iloc[0]["Context"][:200]}...')
    for idx, row in sub.iterrows():
        print(f'  [{row["ID"]}]')
        print(f'  Q: {row["Question"]}')
    print()
