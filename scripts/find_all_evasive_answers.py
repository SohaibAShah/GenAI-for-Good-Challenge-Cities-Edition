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

fluff_words = [
    "qualifying records were identified",
    "provide the necessary",
    "necessary location identifiers",
    "planning follow-up",
    "baseline metrics reported",
    "dataset records and documentation confirm",
    "baseline records",
    "refer to the supplied",
    "can be found in the",
    "consult the documentation",
    "according to the records",
    "as documented in the file",
]

suspicious = []

for idx, row in test_df.iterrows():
    qid = str(row["ID"]).strip()
    q = row["Question"].strip()
    ctx = row.get("Context", "")
    sids = json.loads(row.get("Source_IDs", "[]"))
    
    sol = orch.solve(qid, q, ctx, sids)
    if not sol or not sol.get("answer"):
        suspicious.append((idx, qid, q, "NO SOLUTION / NONE", "None", []))
        continue
        
    ans = sol.get("answer", "").strip()
    sname = sol.get("solver", "")
    ev = sol.get("evidence", sol.get("citations", []))
    
    # Check for fluff / evasion phrases
    found_fluff = [fw for fw in fluff_words if fw in ans.lower()]
    
    # Check if question asks "which" (naming something) but answer contains no proper nouns, or asks for a number but has none
    asks_which = bool(re.search(r'\b(which|who|where|what named|what two|what street|what station|what building|what route)\b', q, re.I))
    
    # Check if asks calculation/number:
    asks_calc = bool(re.search(r'\b(how many|how much|what percentage|in gwh|in m²|what ratio|what total|cost|credit)\b', q, re.I))
    has_num = bool(re.search(r'\d+', ans))
    
    reason = []
    if found_fluff:
        reason.append(f"Fluff phrasing: {found_fluff}")
    if asks_calc and not has_num:
        reason.append("Asks calculation/number but answer contains no digits")
        
    # Check if answer is suspiciously vague or generic
    if len(ans.split()) < 12 and not any(w in ans.lower() for w in ["yes", "no"]):
        reason.append(f"Very short answer ({len(ans.split())} words)")
        
    if reason:
        suspicious.append((idx, qid, q, ans, sname, reason))

print(f"Total suspicious / potentially evasive answers: {len(suspicious)}")
for idx, qid, q, ans, sname, reasons in suspicious:
    print("=" * 80)
    print(f"[{idx}] ID: {qid} | Solver: {sname}")
    print(f"Reasons: {reasons}")
    print(f"Q: {q}")
    print(f"A: {ans}")
