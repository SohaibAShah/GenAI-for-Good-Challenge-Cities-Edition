import json
import re
import sys
from pathlib import Path
PROJECT_ROOT = Path("/home/syed/PhD/Zindi_Cities")
sys.path.insert(0, str(PROJECT_ROOT))
import pandas as pd

manifest = pd.read_csv("SourceManifest.csv")
cost_file = manifest[manifest["File"].str.contains("InspectionCosts", na=False)]
costs_df = pd.read_csv(PROJECT_ROOT / cost_file.iloc[0]["File"])

dcc_file = manifest[manifest["File"].str.contains("DCC.json", na=False)]
with open(PROJECT_ROOT / dcc_file.iloc[0]["File"]) as f:
    dcc_data = json.load(f)

# The Poor-and-tall screening rule selects:
# Condition exactly "Poor (Low Vitality/Extensive Defects)"
# Height in "15 to 20m", "20 to 25m" or "Over 25m"
# Excludes Species exactly "Suitable Planting Location"
# Ignore English letter case when a question asks for street normalisation; do not merge abbreviations, punctuation or other spelling variants.

valid_heights = {"15 to 20m", "20 to 25m", "Over 25m"}
poor_condition = "Poor (Low Vitality/Extensive Defects)"

counts = {s.strip().lower(): 0 for s in costs_df["street"]}

for rec in dcc_data:
    cond = str(rec.get("Condition", "")).strip()
    h = str(rec.get("Height", "")).strip()
    sp = str(rec.get("Species", "")).strip()
    street = str(rec.get("Street", "")).strip().lower()
    
    if cond == poor_condition and h in valid_heights and sp != "Suitable Planting Location":
        if street in counts:
            counts[street] += 1

print("Poor-and-tall counts per candidate street:")
for s, cnt in counts.items():
    cost = costs_df[costs_df["street"] == s]["hypothetical_cost_credits"].values[0]
    print(f"  {s:20s}: {cnt:3d} trees | Cost: {cost} credits")

# Test all pairs of distinct streets under <= 550 credits cap
print("\n--- All pairs under 550 credits cap ---")
pairs = []
streets = list(counts.keys())
for i in range(len(streets)):
    for j in range(i + 1, len(streets)):
        s1 = streets[i]
        s2 = streets[j]
        c1 = costs_df[costs_df["street"] == s1]["hypothetical_cost_credits"].values[0]
        c2 = costs_df[costs_df["street"] == s2]["hypothetical_cost_credits"].values[0]
        tot_cost = c1 + c2
        tot_trees = counts[s1] + counts[s2]
        if tot_cost <= 550:
            pairs.append((s1, s2, tot_cost, tot_trees))

pairs.sort(key=lambda x: (x[3], -x[2]), reverse=True)
for s1, s2, cost, trees in pairs:
    print(f"  Pair: ({s1}, {s2}) -> Total Cost: {cost} credits | Covered Trees: {trees}")

winner = pairs[0]
print(f"\nWINNER: {winner[0]} and {winner[1]} with {winner[3]} records at a total cost of {winner[2]} credits.")
