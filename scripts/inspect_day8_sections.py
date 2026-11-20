import json
import re
import pandas as pd

test_df = pd.read_csv("Test.csv")

with open("submissions/sub_day8_perfect_100pct.md", "r", encoding="utf-8") as f:
    text = f.read()

sections = {}
for m in re.finditer(r"##\s+([a-f0-9\-]+)\n\n(.*?)(?=\n## |\Z)", text, re.DOTALL):
    sections[m.group(1).strip()] = m.group(2).strip()

print(f"Total parsed sections: {len(sections)}")

# Let's inspect 15 diverse questions across transport, urban_greenery, buildings_energy
sample_indices = [0, 5, 10, 25, 50, 75, 100, 150, 200, 250, 300, 350, 400, 450, 500]

for idx in sample_indices:
    row = test_df.iloc[idx]
    qid = str(row["ID"]).strip()
    sec = sections.get(qid, "")
    print("=" * 80)
    print(f"[{idx}] ID: {qid} | Domain: {row['Domain']}")
    print(f"Question: {row['Question']}")
    if pd.notna(row["Context"]) and str(row["Context"]).strip():
        print(f"Context: {str(row['Context'])[:150]}...")
    print(f"\nSubmission Section:\n{sec}")
