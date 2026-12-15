import json
import re
import sys
from pathlib import Path
PROJECT_ROOT = Path("/home/syed/PhD/Zindi_Cities")
sys.path.insert(0, str(PROJECT_ROOT))
import pandas as pd
from collections import defaultdict
from src.tools.orchestrator import ToolOrchestrator

test_df = pd.read_csv("Test.csv")
orch = ToolOrchestrator()

be_df = test_df[test_df["Domain"] == "buildings_energy"]
be_cases = defaultdict(list)
for idx, r in be_df.iterrows():
    be_cases[r["Case_ID"]].append((idx, r))

print(f"Total Buildings & Energy cases: {len(be_cases)}")
print(f"Total Buildings & Energy questions: {len(be_df)}")

case_summary = []
for cid, rows in be_cases.items():
    solvers = []
    has_zeros = 0
    q_texts = []
    ans_texts = []
    
    for idx, r in rows:
        qid = str(r["ID"]).strip()
        sol = orch.solve(qid, r["Question"], r.get("Context", ""), json.loads(r.get("Source_IDs", "[]")))
        sname = sol.get("solver", "None") if sol else "None"
        ans = sol.get("answer", "") if sol else ""
        solvers.append(sname)
        q_texts.append(r["Question"])
        ans_texts.append(ans)
        
    case_summary.append({
        "cid": cid,
        "num_q": len(rows),
        "solvers": list(set(solvers)),
        "q_sample": q_texts[0][:80],
        "ans_sample": ans_texts[0][:100]
    })

print("\nSample of Buildings & Energy Cases:")
for cs in case_summary[:15]:
    print(f"\nCase: {cs['cid']} ({cs['num_q']} Qs) | Solvers: {cs['solvers']}")
    print(f"  Q: {cs['q_sample']}")
    print(f"  A: {cs['ans_sample']}")
