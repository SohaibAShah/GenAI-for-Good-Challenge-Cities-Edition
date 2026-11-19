import pandas as pd
df = pd.read_csv('Test.csv')
for cid in ['c9cf3f62-e562-4130-8335-46767d176646', 'edb0c308-25a6-4c2c-a3bf-22a0c38359bb']:
    sub = df[df['Case_ID'] == cid]
    print(cid, ":", sub['Source_IDs'].iloc[0])
    for idx, r in sub.iterrows():
        print(f"  [{r['ID']}] {r['Question']}")
