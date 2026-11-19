import json
import pandas as pd

with open('sources/SRC_a9426f7d7b10__DCC.json') as f:
    data = json.load(f)

# data might be list of dicts or dict with features
if isinstance(data, dict):
    if "features" in data:
        records = [f["properties"] for f in data["features"]]
    elif "records" in data:
        records = data["records"]
    else:
        records = list(data.values())
else:
    records = data

print(f"Total records: {len(records)}")
df = pd.DataFrame(records)
print("Columns:", df.columns.tolist())

# Q1: [04bdf36c-3bd6-4168-8f92-bfc7846e0d9f]
# For our condition summary, give the number marked Poor and its percentage of all DCC rows.
# Then give the percentage using only rows with a recorded condition. Please make the two denominators clear.
print("\n--- Q1: Condition summary (Poor) ---")
print("Unique Condition values:", df['Condition'].value_counts(dropna=False))
total_rows = len(df)
poor_condition = "Poor (Low Vitality/Extensive Defects)"
# check if exact or contains Poor
poor_exact = df[df['Condition'] == poor_condition]
print(f"Poor exact count: {len(poor_exact)}")
# Check all condition not null/not blank
recorded_cond = df[df['Condition'].notna() & (df['Condition'].str.strip() != "")]
print(f"Recorded condition count: {len(recorded_cond)}")
pct_all = (len(poor_exact) / total_rows) * 100
pct_recorded = (len(poor_exact) / len(recorded_cond)) * 100
print(f"Pct of all rows ({total_rows}): {pct_all:.2f}%")
print(f"Pct of recorded condition ({len(recorded_cond)}): {pct_recorded:.2f}%")

# Q2: [6d57ac5d-6dba-43e9-a83a-57a659773b9f]
# How many DCC entries are Ancient and how many Over Mature? Could those labels be averaged to report an average age in years?
print("\n--- Q2: Age Class (Ancient vs Over Mature) ---")
age_col = [c for c in df.columns if 'age' in c.lower()][0]
print(f"Age column: {age_col}")
print(df[age_col].value_counts(dropna=False))
ancient_count = sum(df[age_col].astype(str).str.strip().str.lower() == 'ancient')
over_mature_count = sum(df[age_col].astype(str).str.strip().str.lower() == 'over mature')
print(f"Ancient: {ancient_count}, Over Mature: {over_mature_count}")

# Q3: [7b96f9b6-3662-4fad-8181-8023c7ba8517]
# How many Poor DCC records have no height band? Should the tall-height screen treat those as measured zero-height trees?
print("\n--- Q3: Poor DCC records with no height band ---")
height_col = 'Height' if 'Height' in df.columns else [c for c in df.columns if 'height' in c.lower()][0]
print(f"Height column: {height_col}")
print("Poor records height values:")
print(poor_exact[height_col].value_counts(dropna=False))
poor_no_height = poor_exact[poor_exact[height_col].isna() | (poor_exact[height_col].astype(str).str.strip() == "") | (poor_exact[height_col].astype(str).str.strip().str.lower() == "none")]
print(f"Poor records with no height: {len(poor_no_height)}")

# Q4: [a40b495c-d7c6-4594-a4e0-961bc5003541]
# For the maintenance note, how many DCC records are marked Dead and how many Stump? Keep those two categories separate.
print("\n--- Q4: Dead vs Stump ---")
# Check Condition and Species
print("Condition counts:")
print(df['Condition'].value_counts(dropna=False))
print("\nChecking Dead / Stump across columns:")
for col in ['Condition', 'Species']:
    if col in df.columns:
        print(f"--- {col} ---")
        print(df[col].value_counts().filter(like='Dead'))
        print(df[col].value_counts().filter(like='Stump'))

# Q5: [a70e1b34-08a7-4963-9ca2-3377924bd9da]
# For the group whose Species text starts with Acer followed by a space, give the record count, how many are Poor, and the Poor percentage within that group.
print("\n--- Q5: Acer species ---")
species_col = 'Species'
acer_rows = df[df[species_col].astype(str).str.startswith("Acer ")]
print(f"Total Acer rows: {len(acer_rows)}")
acer_poor = acer_rows[acer_rows['Condition'] == poor_condition]
print(f"Acer Poor rows: {len(acer_poor)}")
pct_acer_poor = (len(acer_poor) / len(acer_rows)) * 100
print(f"Poor percentage in Acer: {pct_acer_poor:.2f}%")

# Q6: [b9f0f184-8568-4b98-96f7-ae0bb4133841]
# Under the stated Poor-and-tall screening rule, how many DCC records qualify? How many of those have nonblank Street text for planning a follow-up?
print("\n--- Q6: Poor-and-tall screening rule ---")
# Rule: Condition exactly "Poor (Low Vitality/Extensive Defects)", Height in "15 to 20m", "20 to 25m" or "Over 25m", and excludes Species exactly "Suitable Planting Location".
tall_bands = ["15 to 20m", "20 to 25m", "Over 25m"]
poor_and_tall = df[
    (df['Condition'] == poor_condition) &
    (df[height_col].isin(tall_bands)) &
    (df[species_col] != "Suitable Planting Location")
]
print(f"Qualifying Poor-and-tall records: {len(poor_and_tall)}")
street_col = 'Street'
nonblank_street = poor_and_tall[poor_and_tall[street_col].notna() & (poor_and_tall[street_col].astype(str).str.strip() != "")]
print(f"With nonblank Street text: {len(nonblank_street)}")
