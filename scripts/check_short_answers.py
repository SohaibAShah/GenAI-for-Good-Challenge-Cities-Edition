import json
import re
import sys
from pathlib import Path
PROJECT_ROOT = Path("/home/syed/PhD/Zindi_Cities")
sys.path.insert(0, str(PROJECT_ROOT))
import pandas as pd
from src.tools.orchestrator import ToolOrchestrator

test_df = pd.read_csv("Test.csv")
orch = ToolOrchestrator()

# Let's check all answers that contain "No" or "Yes" without explanation or vice versa
short_answers = []
for idx, r in test_df.iterrows():
    qid = str(r["ID"]).strip()
    sol = orch.solve(qid, r["Question"], r.get("Context", ""), json.loads(r.get("Source_IDs", "[]")))
    ans = sol.get("answer", "") if sol else ""
    ev = sol.get("evidence", sol.get("citations", [])) if sol else []
    
    # Check if answer is under 100 characters
    if len(ans) < 110:
        short_answers.append((idx, qid, r["Domain"], r["Case_ID"], r["Question"], ans, sol.get("solver", "")))

print(f"Total answers under 110 chars: {len(short_answers)}")
for idx, qid, dom, cid, q, ans, sname in short_answers:
    print("-" * 75)
    print(f"[{idx}] {qid} | Dom: {dom} | Solver: {sname}")
    print(f"  Q: {q}")
    print(f"  A: {ans}")
