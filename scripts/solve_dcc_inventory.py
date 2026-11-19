#!/usr/bin/env python3
import json
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
dcc_file = PROJECT_ROOT / "sources/SRC_a9426f7d7b10__DCC.json"
meta_file = PROJECT_ROOT / "sources/SRC_9478c20ac637__DCC_metadata.json"

print(f"Loading DCC file: {dcc_file}")
with open(dcc_file, "r") as f:
    data = json.load(f)

if isinstance(data, dict) and "features" in data:
    records = [feat["properties"] for feat in data["features"]]
elif isinstance(data, list):
    records = data
else:
    records = data.get("records", data)

df = pd.DataFrame(records)
print(f"Total rows: {len(df)}")
print(f"Columns: {list(df.columns)}")

# Q1: X/Y or lat/lon columns, and null Street count
coord_cols = [c for c in df.columns if any(k in c.lower() for k in ['x', 'y', 'lat', 'lon', 'coord', 'geom'])]
print(f"Coordinate columns: {coord_cols}")
street_null_count = df['Street'].isna().sum()
street_blank_count = (df['Street'].fillna('').str.strip() == '').sum()
print(f"Street null count: {street_null_count}, blank count: {street_blank_count}")

# Q2: Suitable Planting Location & Condition
spl = df[df['Species'] == 'Suitable Planting Location']
print(f"Suitable Planting Location rows: {len(spl)}")
spl_cond = spl['Condition'].value_counts(dropna=False)
print("Condition distribution for Suitable Planting Location:\n", spl_cond)

# Q3: Distinct ID values and deduplication
id_col = 'ID'
total_rows = len(df)
distinct_ids = df[id_col].nunique()
id_counts = df[id_col].value_counts()
repeated_ids = (id_counts > 1).sum()
discarded_by_dedup = total_rows - distinct_ids
print(f"Total rows: {total_rows}")
print(f"Distinct ID values: {distinct_ids}")
print(f"ID values occurring more than once: {repeated_ids}")
print(f"Rows discarded by ID-only deduplication: {discarded_by_dedup}")

# Q4: Species labels
species_not_null = df['Species'].dropna()
species_unique = species_not_null.nunique()
species_null = df['Species'].isna().sum()
species_blank = (df['Species'].fillna('').str.strip() == '').sum()
print(f"Distinct non-null Species labels: {species_unique}")
print(f"Rows with no Species label (null): {species_null}, (blank): {species_blank}")

# Q5: ID value 0.00E+00
e00_count = (df[id_col].astype(str) == '0.00E+00').sum()
print(f"Rows with exact ID '0.00E+00': {e00_count}")

# Q6: Observation date column
date_cols = [c for c in df.columns if any(k in c.lower() for k in ['date', 'time', 'year', 'obs', 'survey', 'inspec'])]
print(f"Date/time columns: {date_cols}")

with open(meta_file, 'r') as f:
    meta = json.load(f)
print("Metadata keys/dates:", {k: v for k, v in meta.items() if 'date' in k.lower() or 'time' in k.lower() or 'update' in k.lower() or 'created' in k.lower() or 'modified' in k.lower()})
