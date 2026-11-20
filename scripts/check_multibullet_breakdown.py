import json
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
import pandas as pd
from collections import Counter
from src.tools.orchestrator import ToolOrchestrator

test_df = pd.read_csv("Test.csv")
orch = ToolOrchestrator()

multi_bullet_cases = []
multi_bullet_solvers = []

for idx, row in test_df.iterrows():
    qid = str(row["ID"]).strip()
    sol = orch.solve(qid, row["Question"], row.get("Context", ""), json.loads(row.get("Source_IDs", "[]")))
    if sol:
        ev = sol.get("evidence", sol.get("citations", []))
        if isinstance(ev, str):
            ev = [ev]
        if len(ev) >= 2:
            multi_bullet_cases.append(row["Case_ID"])
            multi_bullet_solvers.append(sol.get("solver", "unknown"))

print("Top cases with 2 bullets:")
for c, cnt in Counter(multi_bullet_cases).most_common(15):
    print(f"  {c}: {cnt}")

print("\nTop solvers with 2 bullets:")
for s, cnt in Counter(multi_bullet_solvers).most_common(15):
    print(f"  {s}: {cnt}")
