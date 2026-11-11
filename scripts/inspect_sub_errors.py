#!/usr/bin/env python3
import json
from pathlib import Path

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
checkpoint_path = PROJECT_ROOT / "logs/predictions_checkpoint.json"

with open(checkpoint_path, "r", encoding="utf-8") as f:
    preds = json.load(f)

print(f"Total items in checkpoint: {len(preds)}")

# Check short answers
short_ans = []
for qid, sec in preds.items():
    if "### Evidence" in sec:
        ans = sec.split("### Evidence")[0].replace(f"## {qid}", "").strip()
        if len(ans) < 10:
            short_ans.append((qid, ans, sec))

print(f"\nNumber of answers < 10 chars: {len(short_ans)}")
for qid, ans, full in short_ans[:5]:
    print(f"\nID: {qid} | Ans: '{ans}'")
    print(f"Full Section:\n{full}")
