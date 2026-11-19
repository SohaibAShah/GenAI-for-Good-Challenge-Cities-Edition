import json
import pandas as pd
import numpy as np

# 1. Load DLR
with open("sources/SRC_3670aa7c7878__DLR.json") as f:
    dlr_data = json.load(f)
if isinstance(dlr_data, list):
    dlr_records = dlr_data
elif "features" in dlr_data:
    dlr_records = [feat["properties"] for feat in dlr_data["features"]]
else:
    dlr_records = dlr_data.get("records", dlr_data)
dlr_df = pd.DataFrame(dlr_records)
print(f"Total DLR records: {len(dlr_df)}")

# 2. Load DCC
with open("sources/SRC_a9426f7d7b10__DCC.json") as f:
    dcc_data = json.load(f)
if isinstance(dcc_data, list):
    dcc_records = dcc_data
elif "features" in dcc_data:
    dcc_records = [feat.get("properties", feat.get("attributes", feat)) for feat in dcc_data["features"]]
else:
    dcc_records = dcc_data.get("records", dcc_data)
dcc_df = pd.DataFrame(dcc_records)
print(f"Total DCC records: {len(dcc_df)}")

# =========================================================================
# Case 1: c6891699-3325-4d48-8232-9c1f62795814
# =========================================================================
print("\n" + "="*50 + "\nCASE: c6891699-3325-4d48-8232-9c1f62795814\n" + "="*50)

# Q1: Trimming spaces, nonblank Location text and share of full export
loc_trimmed = dlr_df['Location'].fillna('').astype(str).str.strip()
nonblank_loc = loc_trimmed[loc_trimmed != '']
n_nonblank_loc = len(nonblank_loc)
share_nonblank_loc = (n_nonblank_loc / len(dlr_df)) * 100.0
print(f"Q1: Nonblank Location text: {n_nonblank_loc} / {len(dlr_df)} ({share_nonblank_loc:.2f}%)")

# Q2: Among rows with blank Location text, nonblank Site_name vs both blank
blank_loc_mask = (loc_trimmed == '')
blank_loc_df = dlr_df[blank_loc_mask]
site_trimmed = dlr_df['Site_name'].fillna('').astype(str).str.strip()
blank_loc_site_trimmed = site_trimmed[blank_loc_mask]

has_site_blank_loc = (blank_loc_site_trimmed != '').sum()
both_blank = (blank_loc_site_trimmed == '').sum()
print(f"Q2: Blank Location rows: {len(blank_loc_df)}")
print(f"    Nonblank Site_name: {has_site_blank_loc}")
print(f"    Both blank: {both_blank}")

# Q3: SQL nulls vs trim-aware check for Site_name
sql_nulls = dlr_df['Site_name'].isna().sum()
trim_missing_site = (site_trimmed == '').sum()
nonblank_site = (site_trimmed != '').sum()
print(f"Q3: SQL nulls: {sql_nulls}, Trim-aware missing: {trim_missing_site}, Nonblank: {nonblank_site}")

# Q4: Maximum Act_height records location text
max_act = dlr_df['Act_height'].max()
max_act_rows = dlr_df[dlr_df['Act_height'] == max_act]
print(f"Q4: Max Act_height = {max_act}")
print(f"    Count: {len(max_act_rows)}")
print(max_act_rows[['Tree_code', 'Act_height', 'Location', 'Tree_locn', 'Site_name']])

# =========================================================================
# Case 2: 97e42935-373a-4fd5-aca5-58a2347fa705
# =========================================================================
print("\n" + "="*50 + "\nCASE: 97e42935-373a-4fd5-aca5-58a2347fa705\n" + "="*50)

# Check electoral divisions / areas: Site_name or Location or Ward?
# Let's see columns in dlr_df:
print("DLR columns:", dlr_df.columns.tolist())
# Check which column has 'Foxrock' or 'Ballinteer'
for col in dlr_df.columns:
    m = dlr_df[col].astype(str).str.contains('Foxrock', case=False).sum()
    if m > 0:
        print(f"Column '{col}' matches Foxrock: {m}")

