import pandas as pd
df = pd.read_csv('Test.csv')
for cid in ['8bab663a-1de2-437e-bf70-d154d391c9d6', 'd0d77e7a-bfff-4de6-87ad-bfad287dd04a']:
    sub = df[df['Case_ID'] == cid]
    print(f'=== Case: {cid} ({len(sub)} Qs) ===')
    for idx, row in sub.iterrows():
        print(f'[{row["ID"]}] {row["Question"]}')
    print()
