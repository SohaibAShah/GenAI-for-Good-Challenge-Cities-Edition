import json
import pandas as pd
import numpy as np

with open("sources/SRC_3670aa7c7878__DLR.json") as f:
    dlr_df = pd.DataFrame(json.load(f))

with open("sources/SRC_a9426f7d7b10__DCC.json") as f:
    dcc_df = pd.DataFrame(json.load(f))

print("==================================================")
print("CASE: 97e42935-373a-4fd5-aca5-58a2347fa705")
print("==================================================")
fc = dlr_df[dlr_df['Location'] == 'Foxrock-Carrickmines']
fc_raw_mean = fc['Act_height'].mean()
fc_pos = fc[fc['Act_height'] > 0]
fc_pos_mean = fc_pos['Act_height'].mean()
fc_removed = len(fc) - len(fc_pos)
print(f"Foxrock-Carrickmines: Total={len(fc)}, Raw Mean={fc_raw_mean:.4f} m ({fc_raw_mean:.2f} m)")
print(f"Strictly positive (>0): Total={len(fc_pos)}, Mean={fc_pos_mean:.4f} m ({fc_pos_mean:.2f} m)")
print(f"Number removed: {fc_removed}")

bm = dlr_df[dlr_df['Location'] == 'Ballinteer-Marley']
bm_raw_mean = bm['Act_height'].mean()
print(f"\nBallinteer-Marley: Total={len(bm)}, Raw Mean={bm_raw_mean:.4f} m ({bm_raw_mean:.2f} m)")
print(f"Comparison: Foxrock has {len(fc)} records vs Ballinteer {len(bm)} (Foxrock has more).")
print(f"Higher mean: {'Foxrock' if fc_raw_mean > bm_raw_mean else 'Ballinteer'} ({max(fc_raw_mean, bm_raw_mean):.2f} vs {min(fc_raw_mean, bm_raw_mean):.2f})")

wp = dlr_df[dlr_df['Site_name'] == 'Weston Park']
wp_mean = wp['Act_height'].mean()
print(f"\nWeston Park: Total={len(wp)}, Mean Act_height={wp_mean:.4f} m ({wp_mean:.2f} m)")

print("\n==================================================")
print("CASE: b001176d-7ef5-4b7d-831a-0e80ca450962")
print("==================================================")
# Q1: Spread band 6-9 m in DCC
# Circular crown diameter d in [6, 9] m: Area = pi * (d/2)^2
import math
area_min = math.pi * (6.0 / 2.0)**2
area_max = math.pi * (9.0 / 2.0)**2
print(f"Circle area for d=6m: {area_min:.2f} m² (pi * 3^2 = 9*pi = {9*math.pi:.4f})")
print(f"Circle area for d=9m: {area_max:.2f} m² (pi * 4.5^2 = 20.25*pi = {20.25*math.pi:.4f})")
print(f"Range: {area_min:.2f} m² to {area_max:.2f} m² (or 28.27 m² to 63.62 m²)")

spread_col = 'Spread' if 'Spread' in dcc_df.columns else [c for c in dcc_df.columns if 'spread' in c.lower()][0]
print("DCC Spread value counts:")
print(dcc_df[spread_col].value_counts(dropna=False))
spread_6_9 = dcc_df[dcc_df[spread_col].astype(str).str.contains('6.*9', regex=True)]
print(f"Records carrying 6-9m Spread band: {len(spread_6_9)}")

# Q2: DCC records with no Height value and percentage
height_col = 'Height' if 'Height' in dcc_df.columns else [c for c in dcc_df.columns if 'height' in c.lower()][0]
print("\nDCC Height value counts:")
print(dcc_df[height_col].value_counts(dropna=False))
no_height = dcc_df[dcc_df[height_col].isna() | (dcc_df[height_col].astype(str).str.strip() == '') | (dcc_df[height_col].astype(str).str.lower() == 'none')]
pct_no_height = (len(no_height) / len(dcc_df)) * 100.0
print(f"DCC records with no Height: {len(no_height)} / {len(dcc_df)} ({pct_no_height:.2f}%)")

# Q3: Height band lower edges mean
# What are the height bands?
has_height = dcc_df[~dcc_df.index.isin(no_height.index)].copy()
print(f"\nDCC records with a height band: {len(has_height)}")
# Lower edges:
# e.g., '0 to 5m' -> 0, '5 to 10m' -> 5, '10 to 15m' -> 10, '15 to 20m' -> 15, '20 to 25m' -> 20, 'Over 25m' -> 25
def parse_lower_edge(val):
    s = str(val).strip()
    if 'to' in s:
        return float(s.split('to')[0].strip())
    elif 'over' in s.lower():
        # 'Over 25m' -> 25
        return float(s.lower().replace('over', '').replace('m', '').strip())
    elif 'less' in s.lower() or 'under' in s.lower():
        return 0.0
    return np.nan

has_height['lower_edge'] = has_height[height_col].apply(parse_lower_edge)
print("Lower edge value counts:")
print(has_height['lower_edge'].value_counts())
mean_lower = has_height['lower_edge'].mean()
print(f"Mean of lower edges: {mean_lower:.4f} m ({mean_lower:.2f} m)")

print("\n==================================================")
print("CASE: e487e7dc-5250-4309-b317-1f476706dd13")
print("==================================================")
# Q2: DCC Species vs DLR Common_nam distinct non-null labels
dcc_species = dcc_df['Species'].dropna().astype(str).str.strip()
dcc_species = dcc_species[dcc_species != '']
dcc_unique_species = dcc_species.nunique()

dlr_common = dlr_df['Common_nam'].dropna().astype(str).str.strip()
dlr_common = dlr_common[dlr_common != '']
dlr_unique_common = dlr_common.nunique()
print(f"DCC distinct Species labels: {dcc_unique_species}")
print(f"DLR distinct Common_nam labels: {dlr_unique_common}")

# Q3: DLR Age code 0 vs DCC Newly Planted (Within 5 years)
dlr_age_0 = len(dlr_df[dlr_df['Age'] == 0])
dlr_age_0_str = len(dlr_df[dlr_df['Age'].astype(str).str.strip() == '0'])

dcc_age_col = [c for c in dcc_df.columns if 'age' in c.lower()][0]
dcc_newly_planted = len(dcc_df[dcc_df[dcc_age_col].astype(str).str.contains('Newly Planted', case=False, na=False)])
print(f"DLR Age code 0: {dlr_age_0} (or {dlr_age_0_str})")
print(f"DCC Newly Planted: {dcc_newly_planted}")
