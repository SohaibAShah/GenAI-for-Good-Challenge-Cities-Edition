import json
import sys
from pathlib import Path
PROJECT_ROOT = Path("/home/syed/PhD/Zindi_Cities")
sys.path.insert(0, str(PROJECT_ROOT))
import pandas as pd
from src.tools.orchestrator import ToolOrchestrator

orch = ToolOrchestrator()
test_df = pd.read_csv("Test.csv")
row = test_df[test_df["ID"] == "953f38f1-f263-4aec-a6e7-38cc9885f292"].iloc[0]
sol = orch.solve(row["ID"], row["Question"], row["Context"], json.loads(row["Source_IDs"]))

print("ID:", row["ID"])
print("Question:", row["Question"])
print("Context:", row["Context"])
print("Answer:", sol.get("answer"))
print("Evidence:", sol.get("evidence", sol.get("citations")))
print("Solver:", sol.get("solver"))
