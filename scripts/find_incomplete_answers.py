import json
import re
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
import pandas as pd
from src.tools.orchestrator import ToolOrchestrator

test_df = pd.read_csv("Test.csv")
orch = ToolOrchestrator()

multi_q_issues = []

for idx, row in test_df.iterrows():
    qid = str(row["ID"]).strip()
    q = row["Question"]
    sol = orch.solve(qid, q, row.get("Context", ""), json.loads(row.get("Source_IDs", "[]")))
    ans = sol.get("answer", "") if sol else ""
    
    # Check for question marks
    q_marks = q.count("?")
    
    # Check keywords indicating multiple requirements
    has_and_what = bool(re.search(r'\b(and (what|which|how|why|does|is|can|explain|give|compare))\b', q, re.I))
    has_also = bool(re.search(r'\b(also|both|as well as)\b', q, re.I))
    
    is_multi = (q_marks > 1) or has_and_what or has_also
    
    if is_multi:
        multi_q_issues.append({
            "idx": idx,
            "id": qid,
            "domain": row["Domain"],
            "q_marks": q_marks,
            "q": q,
            "ans": ans,
            "solver": sol.get("solver", "") if sol else "None",
            "ev": sol.get("evidence", sol.get("citations", [])) if sol else []
        })

print(f"Total multi-element candidate questions: {len(multi_q_issues)} / 600")

# Check for answers that are suspiciously short or might miss the second question
short_or_suspect = []
for item in multi_q_issues:
    ans = item["ans"]
    q = item["q"]
    # If question has ? ... ? but answer has only 1 sentence
    sentences = [s.strip() for s in re.split(r'[\.\?!]\s+', ans) if s.strip()]
    if item["q_marks"] >= 2 and len(sentences) <= 1:
        short_or_suspect.append(item)
    elif "explain why" in q.lower() and "because" not in ans.lower() and "due to" not in ans.lower() and "as " not in ans.lower():
        short_or_suspect.append(item)

print(f"Suspiciously short or incomplete answers on multi-part questions: {len(short_or_suspect)}")
for it in short_or_suspect[:15]:
    print("=" * 70)
    print(f"[{it['idx']}] ID: {it['id']} | Solver: {it['solver']}")
    print(f"Q: {it['q']}")
    print(f"A: {it['ans']}")
    print(f"Ev: {it['ev']}")
