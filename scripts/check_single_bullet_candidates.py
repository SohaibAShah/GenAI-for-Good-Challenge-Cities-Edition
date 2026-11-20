import json
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
import pandas as pd
from src.tools.orchestrator import ToolOrchestrator

test_df = pd.read_csv("Test.csv")
orch = ToolOrchestrator()

single_bullet_multi_src = []
single_bullet_multi_part = []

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
        
    if len(ev) == 1:
        if len(sids) > 1:
            single_bullet_multi_src.append((idx, qid, len(sids), sids, q, sol.get("answer", "")[:100], ev[0]))
        if q.count("?") > 1:
            single_bullet_multi_part.append((idx, qid, q, sol.get("answer", "")[:100], ev[0]))

print(f"Total single-bullet questions: {600 - 328} = 272")
print(f"Single-bullet questions with multiple Source_IDs: {len(single_bullet_multi_src)}")
print(f"Single-bullet questions with multiple question marks '?': {len(single_bullet_multi_part)}")

print("\n--- Examples of single-bullet but multiple Source_IDs ---")
for it in single_bullet_multi_src[:5]:
    print(f"[{it[0]}] QID: {it[1]} | Num SIDs: {it[2]} | SIDs: {it[3]}")
    print(f"  Q: {it[4]}")
    print(f"  A: {it[5]}...")
    print(f"  Ev: {it[6]}")
