import sys
sys.path.insert(0, ".")
import re, json, pandas as pd
from src.tools.orchestrator import ToolOrchestrator

orch = ToolOrchestrator()
test_df = pd.read_csv("Test.csv")

truncated = []
for idx, row in test_df.iterrows():
    qid = str(row["ID"]).strip()
    sol = orch.solve(qid, row["Question"], row["Context"], json.loads(row["Source_IDs"]))
    if sol and sol.get("answer"):
        ans = sol["answer"].strip()
        ans_clean = " ".join(ans.split())
        if len(ans_clean) > 270:
            cut = ans_clean[:265].rfind(".")
            if cut > 140:
                shortened = ans_clean[:cut+1]
            else:
                shortened = ans_clean[:260].rsplit(" ", 1)[0] + "."
            truncated.append((qid, len(ans_clean), len(shortened), ans_clean, shortened))

print(f"Total deterministic answers truncated: {len(truncated)} out of 560!")
for qid, orig_l, cut_l, orig, cut in truncated[:10]:
    print(f"\n[{qid}] ({orig_l} -> {cut_l} chars)")
    print("ORIG:", orig)
    print("CUT :", cut)
