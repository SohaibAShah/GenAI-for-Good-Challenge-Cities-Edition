import pandas as pd
import json

df = pd.read_csv('Test.csv')
manifest = pd.read_csv('SourceManifest.csv').set_index('Source_ID')

sncf_cases = [c for c in df['Case_ID'].unique() if 'sncf' in str(c).lower()]
print(f"Total SNCF cases: {len(sncf_cases)}")

for cid in sncf_cases:
    cdf = df[df['Case_ID'] == cid]
    print(f"\n================ Case: {cid} ({len(cdf)} Qs) ================")
    for _, row in cdf.iterrows():
        print(f"  [{row['ID']}] {row['Question']}")
        print(f"  Context: {row['Context']}")
        sids = json.loads(row['Source_IDs'])
        print(f"  Sources: {[s + ' (' + str(manifest.loc[s, 'Original_File']) + ')' for s in sids if s in manifest.index]}")
