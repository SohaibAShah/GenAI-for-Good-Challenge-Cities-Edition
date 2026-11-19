#!/usr/bin/env python3
"""
Test Benchmark on Train.csv using Tool Orchestrator + Qwen2.5:1.5b.
Evaluates using the official illustrated metric:
  Score = 0.8 * correctness + 0.2 * correctness * evidence_support
"""

import json
import os
import sys
import time
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
sys.path.insert(0, str(PROJECT_ROOT))

from src.tools.orchestrator import ToolOrchestrator
from src.evaluator import evaluate_sample

train_df = pd.read_csv(PROJECT_ROOT / "data/raw/Train.csv")
orchestrator = ToolOrchestrator()

results = []
print(f"[*] Running Train Benchmark with Deterministic Tool Orchestrator on {len(train_df)} questions...")

for idx, row in train_df.iterrows():
    qid = row["ID"]
    domain = row["Domain"]
    question = row["Question"]
    context = row["Context"]
    gold_answer = row["Answer"]
    gold_ev_list = json.loads(row["Evidence"])
    source_ids = json.loads(row["Source_IDs"])

    t0 = time.time()
    solved = orchestrator.solve(qid, question, context, source_ids)
    dt = time.time() - t0

    if solved:
        pred_ans = solved["answer"]
        pred_ev = "\n".join(f"- {e}" for e in solved["evidence"])
        solver_name = solved["solver"]
    else:
        pred_ans = "Unsolved"
        pred_ev = ""
        solver_name = "None"

    c, e, score = evaluate_sample(pred_ans, pred_ev, gold_answer, gold_ev_list)

    print(f"\n[{idx+1}/{len(train_df)}] ID: {qid} | Domain: {domain} | Solver: {solver_name}")
    print(f"    Done in {dt*1000:.1f}ms | Correctness: {c} | Evidence: {e} | Score: {score:.3f}")
    print(f"    Pred Ans: {pred_ans[:100]}...")
    print(f"    Gold Ans: {gold_answer[:100]}...")

    results.append({
        "ID": qid,
        "Domain": domain,
        "Solver": solver_name,
        "Correctness": c,
        "Evidence": e,
        "Score": score,
        "Time_ms": dt * 1000
    })

res_df = pd.DataFrame(results)
print("\n" + "=" * 60)
print("BENCHMARK SUMMARY WITH DETERMINISTIC TOOL ORCHESTRATOR")
print("=" * 60)
print(f"Mean Score:       {res_df['Score'].mean():.4f} / 1.0000")
print(f"Mean Correctness: {res_df['Correctness'].mean():.4f} / 1.0000")
print(f"Mean Evidence:    {res_df['Evidence'].mean():.4f} / 1.0000")
print(f"Total Runtime:    {res_df['Time_ms'].sum():.1f} ms")
