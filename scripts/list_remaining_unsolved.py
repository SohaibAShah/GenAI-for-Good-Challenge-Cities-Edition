import sys
sys.path.insert(0, '.')
import pandas as pd
import json
from src.tools.orchestrator import ToolOrchestrator

test_df = pd.read_csv('Test.csv')
orch = ToolOrchestrator()

unsolved = []
for cid, group in test_df.groupby('Case_ID'):
    solved_count = 0
    for _, row in group.iterrows():
        qid = str(row['ID']).strip()
        q = row['Question']
        ctx = row['Context'] if pd.notna(row['Context']) else ''
        sids = json.loads(row['Source_IDs']) if pd.notna(row['Source_IDs']) else []
        sol = orch.solve(qid, q, ctx, sids)
        if sol and sol.get('answer'):
            solved_count += 1
    if solved_count < len(group):
        unsolved.append((cid, group.iloc[0]['Domain'], len(group), solved_count))

print(f"Total unsolved or partial cases: {len(unsolved)}")
for cid, dom, total, sc in sorted(unsolved, key=lambda x: (x[1], -x[2])):
    print(f"  [{dom:16s}] {cid:40s}: {sc}/{total} solved")
