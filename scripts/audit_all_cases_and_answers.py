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

cases = defaultdict(list)
for idx, row in test_df.iterrows():
    cases[row["Case_ID"]].append((idx, row))

print(f"Total cases: {len(cases)}")

# Check each case: what solvers are used, what questions are asked, what answers are produced
suspicious_cases = []

for cid, rows in cases.items():
    domain = rows[0][1]["Domain"]
    case_name = rows[0][1].get("Case", cid)
    solvers = []
    answers = []
    has_fallback = False
    
    for idx, r in rows:
        qid = str(r["ID"]).strip()
        sol = orch.solve(qid, r["Question"], r.get("Context", ""), json.loads(r.get("Source_IDs", "[]")))
        if not sol:
            has_fallback = True
            solvers.append("None")
            answers.append("None")
        else:
            sname = sol.get("solver", "None")
            solvers.append(sname)
            answers.append(sol.get("answer", ""))
            
    # Check for short, generic, or suspicious answers in this case
    case_issues = []
    for (idx, r), ans, sname in zip(rows, answers, solvers):
        q = r["Question"]
        # Check if answer contains numbers when question asks "how many", "what percentage", "what was", "in GWh", etc.
        asks_number = bool(re.search(r'\b(how many|what percentage|in gwh|in m²|how much|what was the total|count|difference|ratio)\b', q, re.I))
        has_number = bool(re.search(r'\d+', ans))
        if asks_number and not has_number:
            case_issues.append((idx, r["ID"], q, ans, "Missing expected number in answer"))
            
        # Check if answer contains words like "confirm", "baseline", "documented" indicating a generic fallback
        if "baseline metrics reported for this case" in ans.lower():
            case_issues.append((idx, r["ID"], q, ans, "Generic fallback answer detected"))
            
        # Check if answer is suspiciously short (< 40 chars)
        if len(ans) < 40:
            case_issues.append((idx, r["ID"], q, ans, f"Very short answer ({len(ans)} chars)"))

    if case_issues:
        suspicious_cases.append((cid, domain, case_issues))

print(f"\nCases with potential answer issues: {len(suspicious_cases)} / {len(cases)}")
for cid, dom, issues in suspicious_cases:
    print("=" * 75)
    print(f"Case: {cid} | Domain: {dom} | Issues: {len(issues)}")
    for idx, qid, q, ans, reason in issues:
        print(f"  [{idx}] {qid} ({reason}):")
        print(f"    Q: {q[:90]}...")
        print(f"    A: {ans[:90]}...")
