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

issues = []

for idx, row in test_df.iterrows():
    qid = str(row["ID"]).strip()
    q = row["Question"].strip()
    ctx = row["Context"] if pd.notna(row["Context"]) else ""
    sids = json.loads(row["Source_IDs"]) if pd.notna(row["Source_IDs"]) else []
    
    sol = orch.solve(qid, q, ctx, sids)
    if not sol:
        continue
    ans = sol.get("answer", "").strip()
    ev = sol.get("evidence", sol.get("citations", []))
    if isinstance(ev, str):
        ev = [ev]
        
    # Split question into distinct sub-questions
    # Look for question marks
    q_parts = [p.strip() for p in q.split("?") if p.strip()]
    
    missing_aspects = []
    
    # Check if a yes/no question is present in one of the parts
    for p in q_parts:
        p_clean = p.strip().lower()
        # Does this part ask a verification/boolean question?
        # e.g., "Does agreement tell us...", "Can I call...", "Is that necessarily inconsistent...", "Did they move..."
        if any(p_clean.startswith(w) for w in ["does ", "did ", "is ", "are ", "can ", "could ", "should ", "was ", "were ", "will ", "would "]):
            # Check if answer contains a yes/no/neither/not/consistent/differ/tell/indicate
            has_bool_ans = any(w in ans.lower() for w in ["yes", "no", "neither", "not ", "cannot", "does not", "did not", "consistent", "inconsistent", "differs", "different", "only reflects", "does tell"])
            if not has_bool_ans:
                missing_aspects.append(f"Boolean question '{p}' might be unaddressed")
                
        # Check if asks "why" or "explain"
        if "why" in p_clean or "explain" in p_clean:
            has_explanation = any(w in ans.lower() for w in ["because", "due to", "since", "as ", "differ", "mix", "case", "space", "reason", "refers to"])
            if not has_explanation:
                missing_aspects.append(f"Explanation question '{p}' might be unaddressed")

    if missing_aspects:
        issues.append({
            "idx": idx,
            "id": qid,
            "q": q,
            "ans": ans,
            "solver": sol.get("solver", ""),
            "missing": missing_aspects
        })

print(f"Total potential missing-aspect questions found: {len(issues)}")
for it in issues:
    print("=" * 75)
    print(f"[{it['idx']}] ID: {it['id']} | Solver: {it['solver']}")
    print(f"Question: {it['q']}")
    print(f"Answer: {it['ans']}")
    print(f"Flags: {it['missing']}")
