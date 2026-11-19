#!/usr/bin/env python3
import json
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
dlr_file = PROJECT_ROOT / "sources/SRC_3670aa7c7878__DLR.json"
meta_file = PROJECT_ROOT / "sources/SRC_2c9766a7c172__DLR_metadata.json"

with open(dlr_file, "r") as f:
    data = json.load(f)

if isinstance(data, dict) and "features" in data:
    records = [feat["properties"] for feat in data["features"]]
elif isinstance(data, list):
    records = data
else:
    records = data.get("records", data)

df = pd.DataFrame(records)
print(f"Total records: {len(df)}")
print(f"Columns: {list(df.columns)}")

print("\n--- Q2: max Act_height ---")
max_val = df['Act_height'].max()
print("Act_height max:", max_val)
print("Records attaining max Act_height:")
print(df[df['Act_height'] == max_val][['Tree_code', 'Act_height', 'Height', 'Common_nam', 'Location', 'Tree_locn']])

print("\n--- Q3: screening exercise ---")
stump = len(df[df['Common_nam'] == 'Stump'])
pit = len(df[df['Common_nam'] == 'Vacant tree pit'])
dead = len(df[df['Common_nam'] == 'Unknown - Dead'])
print(f"Stump: {stump}")
print(f"Vacant tree pit: {pit}")
print(f"Unknown - Dead: {dead}")
excluded_total = stump + pit + dead
remaining = len(df) - excluded_total
print(f"Excluded total: {excluded_total}, Remaining: {remaining}")

print("\n--- Q4: Record 607 location ---")
rec607 = df[df['Tree_code'] == 607]
if len(rec607) == 0:
    rec607 = df[df['Tree_code'] == '607']
print(rec607[['Tree_code', 'Location', 'Tree_locn', 'Act_height', 'Height', 'Age', 'Common_nam']].to_dict(orient='records'))

print("\n--- Q5: Act_height == 0 ---")
zero_act = df[df['Act_height'] == 0]
zero_stump = df[(df['Act_height'] == 0) & (df['Common_nam'] == 'Stump')]
zero_not_stump = df[(df['Act_height'] == 0) & (df['Common_nam'] != 'Stump')]
print(f"Act_height == 0 total: {len(zero_act)}")
print(f"Act_height == 0 and Stump: {len(zero_stump)}")
print(f"Act_height == 0 and NOT Stump: {len(zero_not_stump)}")
print("Common_nam for not stump:")
print(zero_not_stump['Common_nam'].value_counts())

print("\n--- Q6: Height > 0 vs Act_height > 0 ---")
h_gt_0 = len(df[df['Height'] > 0])
act_gt_0 = len(df[df['Act_height'] > 0])
print(f"Height > 0 count: {h_gt_0}")
print(f"Act_height > 0 count: {act_gt_0}")
print(f"Difference: {h_gt_0 - act_gt_0}")

print("\n--- Q7: Height code 4 ---")
h4 = df[df['Height'] == 4]
print(f"Height == 4 record count: {len(h4)}")
print(f"Height == 4 Act_height min: {h4['Act_height'].min()}, max: {h4['Act_height'].max()}, mean: {h4['Act_height'].mean():.2f}")
print("Act_height distribution for Height == 4:")
print(h4['Act_height'].describe())
