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

domain_solvers = defaultdict(lambda: defaultdict(int))
domain_cases = defaultdict(set)
solver_examples = {}

for idx, row in test_df.iterrows():
    qid = str(row["ID"]).strip()
    dom = row["Domain"]
    cid = row["Case_ID"]
    domain_cases[dom].add(cid)
    
    sol = orch.solve(qid, row["Question"], row.get("Context", ""), json.loads(row.get("Source_IDs", "[]")))
    sname = sol.get("solver", "None") if sol else "None"
    domain_solvers[dom][sname] += 1
    if sname not in solver_examples:
        solver_examples[sname] = (qid, row["Question"], sol.get("answer", "") if sol else "")

print("=== DOMAIN BREAKDOWN ===")
for dom in ["transport", "urban_greenery", "buildings_energy"]:
    print(f"\n--- {dom} ({len(domain_cases[dom])} cases, {sum(domain_solvers[dom].values())} questions) ---")
    for sname, cnt in sorted(domain_solvers[dom].items(), key=lambda x: x[1], reverse=True):
        print(f"  {sname:35s}: {cnt:3d} Qs")
