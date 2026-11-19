import pandas as pd
import json

df = pd.read_csv('Test.csv')
manifest = pd.read_csv('SourceManifest.csv').set_index('Source_ID')

ifc_cases = [
    'esplanades-area-completeness',
    'esplanades-assignment-quality',
    'esplanades-bounding-box-screen',
    'esplanades-geometry-and-recorded-values',
    'esplanades-requirements-versus-export',
    'esplanades-source-limits',
    'esplanades-space-and-unit-inventory'
]

for cid in ifc_cases:
    cdf = df[df['Case_ID'] == cid]
    print(f"\n==================================================")
    print(f"CASE: {cid} ({len(cdf)} Qs)")
    print(f"==================================================")
    for _, row in cdf.iterrows():
        print(f"--- QID: {row['ID']} ---")
        print(f"Question: {row['Question']}")
        print(f"Context: {row['Context']}")
        sids = json.loads(row['Source_IDs'])
        print(f"Sources: {[s + ' (' + str(manifest.loc[s, 'Original_File']) + ')' for s in sids if s in manifest.index]}")
