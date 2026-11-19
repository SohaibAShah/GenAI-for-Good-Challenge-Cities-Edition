#!/usr/bin/env python3
import json
import pandas as pd
from pathlib import Path
import sys

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
sys.path.insert(0, str(PROJECT_ROOT))
from src.tools.orchestrator import ToolOrchestrator

test_df = pd.read_csv(PROJECT_ROOT / "data/raw/Test.csv")
orchestrator = ToolOrchestrator()

unsolved_by_case = {}
solved_by_case = {}
total_by_case = {}

for idx, row in test_df.iterrows():
    cid = row["Case_ID"]
    qid = row["ID"]
    q = row["Question"]
    ctx = row["Context"]
    sids = json.loads(row["Source_IDs"])

    total_by_case[cid] = total_by_case.get(cid, 0) + 1
    res = orchestrator.solve(qid, q, ctx, sids)
    if res:
        solved_by_case[cid] = solved_by_case.get(cid, 0) + 1
    else:
        unsolved_by_case[cid] = unsolved_by_case.get(cid, 0) + 1

cases = sorted(total_by_case.keys(), key=lambda c: unsolved_by_case.get(c, 0), reverse=True)
print(f"{'Case ID':45} | {'Tot':3} | {'Slv':3} | {'Unslv':5} | {'Domain'}")
print("-" * 80)
for c in cases[:30]:
    tot = total_by_case[c]
    s = solved_by_case.get(c, 0)
    u = unsolved_by_case.get(c, 0)
    domain = test_df[test_df["Case_ID"] == c]["Domain"].iloc[0]
    print(f"{c:45} | {tot:3d} | {s:3d} | {u:5d} | {domain}")
