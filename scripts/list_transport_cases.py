import sys
sys.path.insert(0, ".")
import pandas as pd
import json

df = pd.read_csv('Test.csv')
from src.tools.orchestrator import ToolOrchestrator
orch = ToolOrchestrator()

trans = df[df['Domain'] == 'transport']
print(f"Transport Cases ({trans['Case_ID'].nunique()} total):")
print("-" * 60)

for cid, grp in trans.groupby('Case_ID'):
    q_total = len(grp)
    sids = json.loads(grp.iloc[0]['Source_IDs'])
    solved = 0
    for idx, row in grp.iterrows():
        sol = orch.solve(str(row['ID']), row['Question'], str(row.get('Context', '')), sids)
        if sol and sol.get('answer'):
            solved += 1
    pct = (solved / q_total) * 100
    status = "SOLVED" if solved == q_total else (f"PARTIAL ({solved}/{q_total})" if solved > 0 else "UNSOLVED")
    print(f"{cid:<40} | {q_total} Qs | {status:<15} | SIDs: {sids[:2]}")
