import pandas as pd
import json

df = pd.read_csv('Test.csv')
greenery = df[df['Domain'] == 'urban_greenery']

# Find cases mentioning Zurich or 3d_trees or register or inventory
zurich_cases = []
for cid, group in greenery.groupby('Case_ID'):
    text = " ".join(group['Question'].tolist() + group['Context'].tolist()).lower()
    sids = " ".join(str(s) for s in group['Source_IDs'].tolist()).lower()
    if any(k in text or k in sids for k in ['zürich', 'zurich', '3d_trees', 'baum', 'register.geojson', 'inventory.geojson', 'irchel']):
        zurich_cases.append(cid)

print(f"Total Zürich greenery cases: {len(zurich_cases)}")
for cid in zurich_cases:
    group = greenery[greenery['Case_ID'] == cid]
    print(f"\n================ Case: {cid} ({len(group)} Qs) ================")
    sids = list(set([sid for sub in group['Source_IDs'].dropna() for sid in json.loads(sub)]))
    print(f"Sources: {sids}")
    for idx, row in group.iterrows():
        print(f"  [{row['ID']}] {row['Question']}")
