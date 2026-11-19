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

subset = test_df[test_df["Case_ID"] == "3c661371-f250-4a62-b2b3-1ebefd43a573"]
for idx, row in subset.iterrows():
    qid = row["ID"]
    res = orchestrator.solve(qid, row["Question"], row["Context"], json.loads(row["Source_IDs"]))
    status = "SOLVED" if res else "UNSOLVED"
    print(f"[{qid}] {status}")
    if not res:
        print(f"Q: {row['Question']}")
        print(f"Context: {row['Context']}")
        print("-" * 50)
