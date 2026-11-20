import json
import re
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
import pandas as pd
from src.tools.orchestrator import ToolOrchestrator
from scripts.tune_evidence_budget import precision_format_bullet

orch = ToolOrchestrator()
test_df = pd.read_csv("Test.csv")

sample_indices = [0, 8, 12, 25, 45, 50, 75, 100, 147, 200, 264, 314, 331, 404, 450, 500, 519]

for idx in sample_indices:
    row = test_df.iloc[idx]
    qid = str(row["ID"]).strip()
    sol = orch.solve(qid, row["Question"], row.get("Context", ""), json.loads(row.get("Source_IDs", "[]")))
    ev_list = sol.get("evidence", sol.get("citations", []))
    if isinstance(ev_list, str):
        ev_list = [ev_list]
    print("=" * 70)
    print(f"[{idx}] QID: {qid} | Solver: {sol.get('solver')}")
    print(f"Raw evidence ({len(ev_list)}):")
    for r in ev_list[:2]:
        print(f"  RAW:   {r}")
        print(f"  TUNED: {precision_format_bullet(r, max_loc=42, max_claim=50)}")
