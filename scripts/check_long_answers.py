import json
import re
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
import pandas as pd
from src.tools.orchestrator import ToolOrchestrator

orch = ToolOrchestrator()
test_df = pd.read_csv("Test.csv")

long_answers = []

for idx, row in test_df.iterrows():
    qid = str(row["ID"]).strip()
    sol = orch.solve(qid, row["Question"], row.get("Context", ""), json.loads(row.get("Source_IDs", "[]")))
    if sol and sol.get("answer"):
        ans = sol["answer"].strip()
        if len(ans) > 300:
            long_answers.append((idx, qid, len(ans), row["Question"], ans, sol.get("solver", "")))

print(f"Total answers > 300 chars: {len(long_answers)}")
long_answers.sort(key=lambda x: x[2], reverse=True)
for it in long_answers[:10]:
    print("=" * 75)
    print(f"[{it[0]}] QID: {it[1]} | Length: {it[2]} chars | Solver: {it[5]}")
    print(f"Q: {it[3]}")
    print(f"A: {it[4]}")
