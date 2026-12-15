import json
import re
import sys
from pathlib import Path
PROJECT_ROOT = Path("/home/syed/PhD/Zindi_Cities")
sys.path.insert(0, str(PROJECT_ROOT))
import pandas as pd
from src.tools.orchestrator import ToolOrchestrator

orch = ToolOrchestrator()
test_df = pd.read_csv("Test.csv")

# Let's inspect all questions where the answer seems generic or doesn't directly answer the question
all_records = []

for idx, row in test_df.iterrows():
    qid = str(row["ID"]).strip()
    q = row["Question"].strip()
    ctx = row.get("Context", "")
    sids = json.loads(row.get("Source_IDs", "[]"))
    cid = row["Case_ID"]
    dom = row["Domain"]
    
    sol = orch.solve(qid, q, ctx, sids)
    ans = sol.get("answer", "") if sol else ""
    sname = sol.get("solver", "None") if sol else "None"
    ev = sol.get("evidence", sol.get("citations", [])) if sol else []
    
    all_records.append({
        "idx": idx,
        "qid": qid,
        "cid": cid,
        "dom": dom,
        "q": q,
        "ans": ans,
        "solver": sname,
        "ev": ev
    })

df_res = pd.DataFrame(all_records)
print(f"Total evaluated questions: {len(df_res)}")

# Let's check distribution of answer lengths
print("Answer length stats:")
print(df_res["ans"].apply(len).describe())

# Check questions that might have failed to compute numbers when asked
def check_suspicious(r):
    q = r["q"].lower()
    a = r["ans"].lower()
    
    # If question asks for a specific calculation, check if answer contains numbers
    if any(k in q for k in ["how many", "what percentage", "in gwh", "in kwh", "in m²", "in hectares", "how much", "what was the total", "ratio", "difference"]):
        if not re.search(r'\d+', a):
            return "Missing number"
            
    # If question asks "which" (selection)
    if any(k in q for k in ["which street", "which building", "which city", "which station", "which route", "which two"]):
        # Check if answer names something
        if len(a.split()) < 5:
            return "Too short selection"
            
    # Check for placeholder phrases
    if any(k in a for k in ["qualifying records", "baseline metrics", "documented in the records"]):
        return "Generic phrasing"
        
    return "OK"

df_res["audit"] = df_res.apply(check_suspicious, axis=1)
print("\nAudit results:")
print(df_res["audit"].value_counts())

bad = df_res[df_res["audit"] != "OK"]
print(f"\nFlagged questions: {len(bad)}")
for idx, r in bad.iterrows():
    print("=" * 70)
    print(f"[{r['idx']}] QID: {r['qid']} | Domain: {r['dom']} | Audit: {r['audit']}")
    print(f"Solver: {r['solver']}")
    print(f"Q: {r['q']}")
    print(f"A: {r['ans']}")
