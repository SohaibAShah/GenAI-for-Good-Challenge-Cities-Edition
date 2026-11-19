import pandas as pd
import json
import datetime

c22 = pd.read_csv("sources/SRC_7001d790487c__certificates-2022.csv")
c23 = pd.read_csv("sources/SRC_132890ec7ad3__certificates-2023.csv")
c25 = pd.read_csv("sources/SRC_cbb06cd08102__certificates-2025.csv")

print("--- 4defb7fa-ade8-42cb-8388-157b05fb735a ---")
# Q1: Civic Offices kgCO2 indicator
civic_25 = c25[c25['Building'] == 'Civic Offices'].iloc[0]
print("Civic Offices 2025:")
print(f"  kgCO2 indicator: {civic_25['kgCO2 indicator']}, Total m²: {civic_25['Total m²']}")

# Q2: Which 2025 entry has no Previous Rating?
no_prev = c25[c25['Previous Rating'].isna()]
print("\nEntries with no Previous Rating in 2025:")
for _, r in no_prev.iterrows():
    print(f"  {r['Building']} (ID={r['ID']}, Rating={r['Current Rating']})")

# Q3: Valid Until = 46173 in spreadsheet date
# Excel dates: day 1 is 1899-12-31 or 1900-01-01 (with 1900 leap year bug)
# Standard Excel serial: 46173 -> datetime(1899, 12, 30) + timedelta(days=46173)
excel_base = datetime.date(1899, 12, 30)
dt_46173 = excel_base + datetime.timedelta(days=46173)
print(f"\n46173 Excel date: {dt_46173.strftime('%Y-%m-%d')} ({dt_46173.strftime('%d %B %Y')})")
# Let's check which row has 46173
print(c25[c25['Valid Until'] == 46173][['Building', 'Valid Until', 'Current Rating']])

# Q4: Central Library between 2023 and 2025
cl_23 = c23[c23['Building'] == 'Central Library'].iloc[0]
cl_25 = c25[c25['Building'] == 'Central Library'].iloc[0]
print("\nCentral Library:")
print(f"  2023: Rating={cl_23['Current Rating']}, Elec={cl_23['Electricity kWh/m²/yr']}, Total m²={cl_23['Total m²']}")
print(f"  2025: Rating={cl_25['Current Rating']}, Elec={cl_25['Electricity kWh/m²/yr']}, Total m²={cl_25['Total m²']}")
print(f"  Elec diff = {cl_25['Electricity kWh/m²/yr'] - cl_23['Electricity kWh/m²/yr']:.2f} kWh/m²/yr")

print("\n--- 0aca42d2-868a-44a2-b6f8-7779ddab886f ---")
# Civic Offices ID across 2022, 2023, 2025
print("Civic Offices IDs:")
print("  2022:", c22[c22['Building']=='Civic Offices'][['ID', 'Building']].to_dict('records'))
print("  2023:", c23[c23['Building']=='Civic Offices'][['ID', 'Building']].to_dict('records'))
print("  2025:", c25[c25['Building']=='Civic Offices'][['ID', 'Building']].to_dict('records'))

print("Building with ID 852:")
print("  2022:", c22[c22['ID']==852][['ID', 'Building']].to_dict('records'))
print("  2023:", c23[c23['ID']==852][['ID', 'Building']].to_dict('records'))
print("  2025:", c25[c25['ID']==852][['ID', 'Building']].to_dict('records'))

print("Building with ID 935:")
print("  2022:", c22[c22['ID']==935][['ID', 'Building']].to_dict('records'))
print("  2023:", c23[c23['ID']==935][['ID', 'Building']].to_dict('records'))
print("  2025:", c25[c25['ID']==935][['ID', 'Building']].to_dict('records'))

print("\n--- 3d06119d-bee5-451d-9d51-c8b05ad5ce03 ---")
# Check GeoJSON files
for gj_file in ["sources/SRC_001ef98f058f__certificates-2022.geojson", "sources/SRC_ed3535b00aaa__certificates-2025.geojson"]:
    with open(gj_file, 'r') as f:
        data = json.load(f)
    feats = data.get('features', [])
    valid_geoms = sum(1 for feat in feats if feat.get('geometry') is not None and feat.get('geometry', {}).get('coordinates'))
    print(f"{gj_file}: {len(feats)} features, {valid_geoms} usable geometries")
    for feat in feats[:3]:
        print("  Sample feat geometry:", feat.get('geometry'))

print("\n--- 73089352-2bae-4c81-b856-ca29222e8df8 ---")
print(f"2022 count: {len(c22)}, 2023 count: {len(c23)}, 2025 count: {len(c25)}")
common_3 = set(c22['Building']).intersection(set(c23['Building'])).intersection(set(c25['Building']))
print(f"Appear in all three: {len(common_3)}")
