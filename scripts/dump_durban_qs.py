import pandas as pd
import json

df = pd.read_csv('Test.csv')
durban = df[df['Case_ID'].str.startswith('durban')]

for cid, grp in durban.groupby('Case_ID'):
    print(f"\n=======================================================")
    print(f"CASE: {cid} ({len(grp)} Qs)")
    print(f"=======================================================")
    for _, row in grp.iterrows():
        print(f"--- QID: {row['ID']} ---")
        print(f"Question: {row['Question']}")
        print(f"Context: {row['Context']}")
