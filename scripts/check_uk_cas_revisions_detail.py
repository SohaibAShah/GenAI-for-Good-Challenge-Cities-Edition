import pandas as pd

rev_df = pd.read_csv("sources/SRC_19af4c6b9290__dft-road-casualty-statistics-historical-revisions-data.csv")
print("Total rows:", len(rev_df))
print("Distinct accident_index:", rev_df['accident_index'].nunique())
match = rev_df[rev_df['accident_index'] == '199850A310813']
for _, r in match.iterrows():
    print(dict(r))

# Check Understanding-historical-road-safety-data.txt for vehicle_type 9 and six-digit coordinates
with open("sources/SRC_cd8e4f0d2a47__Understanding-historical-road-safety-data.txt", "r") as f:
    text = f.read()

print("\n--- Searching guidance for vehicle_type 9 and grid coordinates ---")
for kw in ["vehicle_type 9", "vehicle type 9", "grid", "coordinate", "accuracy", "car", "Northern Ireland", "damage-only"]:
    lines = [l for l in text.split('\n') if kw.lower() in l.lower()]
    if lines:
        print(f"\nKeyword '{kw}':")
        for l in lines[:4]:
            print("  ", l)
