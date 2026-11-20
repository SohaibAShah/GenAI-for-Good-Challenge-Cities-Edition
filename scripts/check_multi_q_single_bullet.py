import json
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
import pandas as pd
from src.tools.orchestrator import ToolOrchestrator

test_df = pd.read_csv("Test.csv")
orch = ToolOrchestrator()

multi_q_single_bullet = []

for idx, row in test_df.iterrows():
    qid = str(row["ID"]).strip()
    q = row["Question"].strip()
    ctx = row["Context"] if pd.notna(row["Context"]) else ""
    sids = json.loads(row["Source_IDs"]) if pd.notna(row["Source_IDs"]) else []
    
    sol = orch.solve(qid, q, ctx, sids)
    if not sol:
        continue
    ev = sol.get("evidence", sol.get("citations", []))
    if isinstance(ev, str):
        ev = [ev]
        
    if len(ev) == 1 and q.count("?") > 1:
        multi_q_single_bullet.append({
            "idx": idx,
            "id": qid,
            "q": q,
            "ans": sol.get("answer", ""),
            "ev": ev[0],
            "solver": sol.get("solver", ""),
            "sids": sids
        })

print(f"Total single-bullet questions with multiple '?': {len(multi_q_single_bullet)}")
for it in multi_q_single_bullet[:15]:
    print("=" * 70)
    print(f"[{it['idx']}] ID: {it['id']} | Solver: {it['solver']}")
    print(f"Q: {it['q']}")
    print(f"A: {it['ans']}")
    print(f"Ev: {it['ev']}")
