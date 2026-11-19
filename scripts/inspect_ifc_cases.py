import pandas as pd
import json

df = pd.read_csv('Test.csv')
manifest = pd.read_csv('SourceManifest.csv').set_index('Source_ID')

ifc_cases = []
for cid, group in df.groupby('Case_ID'):
    sids = list(set([sid for sub in group['Source_IDs'].dropna() for sid in json.loads(sub)]))
    files = [str(manifest.loc[s, 'Original_File']) for s in sids if s in manifest.index]
    if any('.ifc' in f.lower() for f in files):
        ifc_cases.append(cid)

print(f"Total IFC BIM cases: {len(ifc_cases)}")
for cid in ifc_cases:
    group = df[df['Case_ID'] == cid]
    print(f"\n================ Case: {cid} ({len(group)} Qs) ================")
    for idx, row in group.iterrows():
        print(f"  [{row['ID']}] {row['Question']}")
