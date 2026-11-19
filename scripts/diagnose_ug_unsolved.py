import sys
sys.path.insert(0, '.')
import pandas as pd
import json
from src.tools.orchestrator import ToolOrchestrator

test_df = pd.read_csv('Test.csv')
orch = ToolOrchestrator()
manifest = pd.read_csv('SourceManifest.csv').set_index('Source_ID')

ug_unsolved = []
for cid, group in test_df.groupby('Case_ID'):
    if group.iloc[0]['Domain'] == 'urban_greenery':
        solved_q = sum(1 for _, row in group.iterrows() if orch.solve(str(row['ID']).strip(), row['Question'], row['Context'] if pd.notna(row['Context']) else '', json.loads(row['Source_IDs']) if pd.notna(row['Source_IDs']) else []))
        if solved_q < len(group):
            ug_unsolved.append((cid, len(group), solved_q, list(set([s for sids in group['Source_IDs'].dropna() for s in json.loads(sids)]))))

print(f"Total unsolved in urban_greenery: {len(ug_unsolved)}")
ug_source_cases = {}
for cid, total, sc, sids in ug_unsolved:
    files = tuple(sorted([str(manifest.loc[s, 'Original_File']) for s in sids if s in manifest.index]))
    ug_source_cases.setdefault(files, []).append((cid, total, sc))

for files, cases in sorted(ug_source_cases.items(), key=lambda x: -len(x[1])):
    print(f"\nFiles: {files} -> {len(cases)} cases ({sum(t for _, t, _ in cases)} Qs)")
    for c, t, sc in cases:
        print(f"  - {c} ({sc}/{t} Qs)")
