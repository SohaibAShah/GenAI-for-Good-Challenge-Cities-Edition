#!/usr/bin/env python3
import json
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
test_df = pd.read_csv(PROJECT_ROOT / "data/raw/Test.csv")

import sys
sys.path.insert(0, str(PROJECT_ROOT))
from src.tools.orchestrator import ToolOrchestrator

orchestrator = ToolOrchestrator()
solved_count = 0
solver_breakdown = {}

for idx, row in test_df.iterrows():
    qid = row["ID"]
    q = row["Question"]
    ctx = row["Context"]
    sids = json.loads(row["Source_IDs"])

    res = orchestrator.solve(qid, q, ctx, sids)
    if res:
        solved_count += 1
        s = res["solver"]
        solver_breakdown[s] = solver_breakdown.get(s, 0) + 1

print(f"Total Test questions: {len(test_df)}")
print(f"Deterministically solved: {solved_count} / {len(test_df)} ({solved_count / len(test_df) * 100:.1f}%)")
print("\nBreakdown by solver:")
for k, v in sorted(solver_breakdown.items(), key=lambda x: x[1], reverse=True):
    print(f"  {k:28s}: {v:3d} questions")
