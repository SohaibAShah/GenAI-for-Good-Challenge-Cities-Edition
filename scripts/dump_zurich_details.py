import pandas as pd
import json

df = pd.read_csv('Test.csv')
manifest = pd.read_csv('SourceManifest.csv').set_index('Source_ID')

cases = [
    'coverage-and-time',
    'cross-source-record-linking',
    'drawing-analysis',
    'geometry-and-source-meaning',
    'hypothetical-neighbourhood',
    'irchel-cohort',
    'three-dimensional-representation'
]

for cid in cases:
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
