import json
import pandas as pd
import numpy as np

with open("sources/SRC_3670aa7c7878__DLR.json") as f:
    dlr_data = json.load(f)
dlr_df = pd.DataFrame(dlr_data)

with open("sources/SRC_a9426f7d7b10__DCC.json") as f:
    dcc_data = json.load(f)
dcc_df = pd.DataFrame(dcc_data)

# Case 2: 97e42935-373a-4fd5-aca5-58a2347fa705
# Check values in Site_name and Location
print("Site_name values containing Foxrock:")
print(dlr_df[dlr_df['Site_name'].str.contains('Foxrock', case=False, na=False)]['Site_name'].value_counts())

print("\nLocation values containing Foxrock:")
print(dlr_df[dlr_df['Location'].str.contains('Foxrock', case=False, na=False)]['Location'].value_counts().head(5))

print("\nCheck 'Foxrock-Carrickmines' exact:")
fc = dlr_df[(dlr_df['Site_name'] == 'Foxrock-Carrickmines') | (dlr_df['Location'] == 'Foxrock-Carrickmines')]
print(f"Exact match count: {len(fc)}")
for c in dlr_df.columns:
    m = dlr_df[dlr_df[c].astype(str).str.contains('Foxrock-Carrickmines', case=False, na=False)]
    if len(m):
        print(f"Col {c} has {len(m)} matches for Foxrock-Carrickmines")

print("\nCheck 'Ballinteer-Marley':")
for c in dlr_df.columns:
    m = dlr_df[dlr_df[c].astype(str).str.contains('Ballinteer-Marley', case=False, na=False)]
    if len(m):
        print(f"Col {c} has {len(m)} matches for Ballinteer-Marley")

print("\nCheck 'Weston Park':")
for c in dlr_df.columns:
    m = dlr_df[dlr_df[c].astype(str).str.contains('Weston Park', case=False, na=False)]
    if len(m):
        print(f"Col {c} has {len(m)} matches for Weston Park")

