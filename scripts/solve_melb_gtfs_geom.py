import pandas as pd
import networkx as nx
from pyproj import Geod

geod = Geod(ellps="WGS84")

stops = pd.read_csv("sources/SRC_9d999a4195e2__stops.txt", low_memory=False)
pathways = pd.read_csv("sources/SRC_4777e72e4288__pathways.txt")
levels = pd.read_csv("sources/SRC_5c706a161653__levels.txt")

print("="*50 + "\nCASE: geometry-versus-network-access\n" + "="*50)

# Q1: Flagstaff Williams St entrance level index 0 and platform 1 on index -3
# Absolute difference is |0 - (-3)| = 3.
# Can we call it a three-metre drop?
# ReadingGuide states: "Level indices order levels and do not measure height."
# So no, level indices are ordinal relative floor identifiers, not elevation or vertical distance in metres.
print("Q1: Absolute difference = 3. Level indices order levels and do not measure vertical height/distance in metres.")

# Let's find Platform 9
p9 = stops[stops['stop_name'].str.contains('Platform 9', case=False, na=False) | (stops['stop_id'].astype(str) == '10928') | stops['stop_name'].str.contains('9', case=False, na=False)]
print("Possible Platform 9 stops:\n", p9[['stop_id', 'stop_name', 'location_type', 'parent_station', 'stop_lat', 'stop_lon']].head(20))

# Also check Flagstaff platform 1
fgs_p1 = stops[stops['stop_id'] == '10920'].iloc[0]
print("Flagstaff Platform 1 (10920):\n", fgs_p1[['stop_id', 'stop_name', 'stop_lat', 'stop_lon', 'parent_station']])

# Q4: Within 100 metres of Flagstaff platform 1 (stop 10920)
# Distances are WGS84 ellipsoidal, with radius boundaries included (<= 100.0 m)
# Native location categories: location_type blank/0 = stop/platform, 1 = station, 2 = entrance, 3 = generic node
dists_to_fgs_p1 = []
lat1, lon1 = fgs_p1['stop_lat'], fgs_p1['stop_lon']
for idx, r in stops.iterrows():
    if pd.notna(r['stop_lat']) and pd.notna(r['stop_lon']):
        _, _, d = geod.inv(lon1, lat1, r['stop_lon'], r['stop_lat'])
        if d <= 100.0:
            dists_to_fgs_p1.append((r['stop_id'], r['stop_name'], r['location_type'], r['parent_station'], d))

df_near = pd.DataFrame(dists_to_fgs_p1, columns=['stop_id', 'stop_name', 'location_type', 'parent_station', 'dist'])
print(f"\nQ4: Total location records within 100m of Flagstaff P1: {len(df_near)}")
lt_near = df_near['location_type'].fillna(0).astype(int)
print("Breakdown by location_type:\n", lt_near.value_counts())
plat_near = df_near[lt_near == 0]
print(f"Stop/platform-coded rows (0): {len(plat_near)}")
distinct_parents = plat_near['parent_station'].dropna().nunique()
print(f"Distinct parent_station keys for platform rows: {distinct_parents}")
print(plat_near[['stop_id', 'stop_name', 'parent_station', 'dist']])
