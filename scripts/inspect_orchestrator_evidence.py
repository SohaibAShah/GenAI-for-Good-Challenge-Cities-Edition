import json
import sys
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
import pandas as pd
from collections import Counter
from src.tools.orchestrator import ToolOrchestrator

orch = ToolOrchestrator()
test_df = pd.read_csv("Test.csv")

ev_counts = []
ev_examples = []
bullet_lens = []
ans_lens = []

for idx, row in test_df.iterrows():
    qid = str(row["ID"]).strip()
    q_text = row["Question"]
    ctx = row["Context"] if pd.notna(row["Context"]) else ""
    sids = json.loads(row["Source_IDs"]) if pd.notna(row["Source_IDs"]) else []
    
    sol = orch.solve(qid, q_text, ctx, sids)
    if sol:
        ev = sol.get("evidence", sol.get("citations", []))
        if isinstance(ev, str):
            ev = [ev]
        ev_counts.append(len(ev))
        ans = sol.get("answer", "")
        ans_lens.append(len(ans))
        for b in ev:
            bullet_lens.append(len(str(b)))
        if len(ev) > 1 and len(ev_examples) < 10:
            ev_examples.append((qid, q_text, ans, ev))
    else:
        ev_counts.append(0)

print(f"Total questions: {len(test_df)}")
print("Orchestrator evidence count distribution (before truncation):")
print(Counter(ev_counts))

print(f"\nAverage answer length (chars): {sum(ans_lens)/len(ans_lens):.1f}")
print(f"Max answer length: {max(ans_lens)}, Min: {min(ans_lens)}")
if bullet_lens:
    print(f"Average bullet length (chars): {sum(bullet_lens)/len(bullet_lens):.1f}")
    print(f"Max bullet length: {max(bullet_lens)}, Min: {min(bullet_lens)}")

print("\n--- Examples of multi-evidence in orchestrator ---")
for qid, q, a, ev in ev_examples[:5]:
    print(f"\nQID: {qid}")
    print(f"Question: {q[:100]}...")
    print(f"Answer: {a[:120]}...")
    print(f"Evidence ({len(ev)} bullets):")
    for b in ev:
        print(f"  {b}")
