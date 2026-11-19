import geopandas as gpd
import pandas as pd
import numpy as np
from shapely.geometry import Point
from pyproj import Transformer
import math

park = gpd.read_file('sources/SRC_532eef0afda1__anlagenbaeume.geojson')
street = gpd.read_file('sources/SRC_ec49599c7cc8__strassenbaeume.geojson')

print(f"Park features: {len(park)}")
print(f"Street features: {len(street)}")
print(f"Total features: {len(park) + len(street)}")

# CRS check
print("Park CRS:", park.crs)
print("Street CRS:", street.crs)

# =========================================================================
# Case 1: berlin-biodiversity-summaries (4 Qs)
# =========================================================================
print("\n" + "="*50 + "\nCASE: berlin-biodiversity-summaries\n" + "="*50)

# Q1: Which Latin genus is most common in the supplied records? Give its count and share of all returned trees, combining both layers.
combined_gattung = pd.concat([park['gattung'], street['gattung']]).dropna()
top_genus = combined_gattung.value_counts().index[0]
top_genus_cnt = combined_gattung.value_counts().iloc[0]
total_trees = len(park) + len(street)
genus_share = (top_genus_cnt / total_trees) * 100.0
print(f"Q1: Most common genus: {top_genus}, count: {top_genus_cnt}, share: {genus_share:.2f}% (denominator {total_trees})")

# Q2: Is Tilia equally common in the park and street layers? Give its percentage within each layer using that layer's own number of records.
park_tilia = (park['gattung'].str.lower() == 'tilia').sum()
street_tilia = (street['gattung'].str.lower() == 'tilia').sum()
pct_park_tilia = (park_tilia / len(park)) * 100.0
pct_street_tilia = (street_tilia / len(street)) * 100.0
print(f"Q2: Park Tilia: {park_tilia}/{len(park)} ({pct_park_tilia:.2f}%), Street Tilia: {street_tilia}/{len(street)} ({pct_street_tilia:.2f}%)")

# Q3: How many distinct native art_bot labels and gattung labels occur across the two layers? Can the art_bot label count simply be presented as a count of biological species?
combined_art_bot = pd.concat([park['art_bot'], street['art_bot']]).dropna().unique()
combined_gattung_unique = combined_gattung.unique()
print(f"Q3: Distinct art_bot labels: {len(combined_art_bot)}, Distinct gattung labels: {len(combined_gattung_unique)}")

# Q4: A colleague averaged the park and street Tilia percentages to describe all returned trees. Is that the correct overall share? Give the pooled percentage and explain the weighting.
pooled_tilia = park_tilia + street_tilia
pooled_pct = (pooled_tilia / total_trees) * 100.0
unweighted_avg = (pct_park_tilia + pct_street_tilia) / 2.0
print(f"Q4: Pooled Tilia: {pooled_tilia}/{total_trees} ({pooled_pct:.2f}%). Simple average is {unweighted_avg:.2f}%. Weighting must use record counts (838 vs 395).")

# =========================================================================
# Case 2: berlin-coverage-and-boundaries (4 Qs)
# =========================================================================
print("\n" + "="*50 + "\nCASE: berlin-coverage-and-boundaries\n" + "="*50)

# Q1: Check the returned points against the inclusive box 391000 <= easting <= 392000 and 5819500 <= northing <= 5820500. Which gisid is outside, which edge does it cross, and by how many metres?
# EPSG is 25833 (ETRS89 / UTM zone 33N)
# Let's check coords of all points
outside_pts = []
for df, layer in [(park, 'park'), (street, 'street')]:
    for idx, row in df.iterrows():
        x = row.geometry.x
        y = row.geometry.y
        gid = row['gisid']
        if not (391000 <= x <= 392000 and 5819500 <= y <= 5820500):
            outside_pts.append((gid, layer, x, y))

print(f"Points outside box: {len(outside_pts)}")
for gid, layer, x, y in outside_pts:
    dx_min = 391000 - x
    dx_max = x - 392000
    dy_min = 5819500 - y
    dy_max = y - 5820500
    print(f"  {gid} ({layer}): x={x:.3f}, y={y:.3f} -> dx_min={dx_min:.3f}, dx_max={dx_max:.3f}, dy_min={dy_min:.3f}, dy_max={dy_max:.3f}")

# Q2: For our study box, keep only points with 391000 <= easting <= 392000 and 5819500 <= northing <= 5820500, including the boundary. How many park and street records remain, and how many records are removed?
park_inside = sum((park.geometry.x >= 391000) & (park.geometry.x <= 392000) & (park.geometry.y >= 5819500) & (park.geometry.y <= 5820500))
street_inside = sum((street.geometry.x >= 391000) & (street.geometry.x <= 392000) & (street.geometry.y >= 5819500) & (street.geometry.y <= 5820500))
park_removed = len(park) - park_inside
street_removed = len(street) - street_inside
print(f"Q2: Park remaining: {park_inside} (removed {park_removed}), Street remaining: {street_inside} (removed {street_removed}), Total removed: {park_removed + street_removed}")

# Q4: Distinct registered trees split between park and street
print(f"Q4: Park distinct trees: {len(park['gisid'].unique())}, Street distinct trees: {len(street['gisid'].unique())}")

# =========================================================================
# Case 3: berlin-crown-modelling (4 Qs)
# =========================================================================
print("\n" + "="*50 + "\nCASE: berlin-crown-modelling\n" + "="*50)

# Tree 00008100_0029b9f2 and 00008100_0029b9f6
t1 = park[park['gisid'] == '00008100_0029b9f2'].iloc[0]
t2 = park[park['gisid'] == '00008100_0029b9f6'].iloc[0]
p1 = t1.geometry
p2 = t2.geometry
d1 = t1['kronedurch']
d2 = t2['kronedurch']
r1 = d1 / 2.0
r2 = d2 / 2.0
c1 = p1.buffer(r1)
c2 = p2.buffer(r2)
dist12 = p1.distance(p2)
inter_area = c1.intersection(c2).area
union_area = c1.union(c2).area
print(f"Tree 1: diam={d1}, r={r1}; Tree 2: diam={d2}, r={r2}; Centre distance={dist12:.3f} m")
print(f"Q1: Overlap (intersection) area: {inter_area:.2f} m2")
print(f"Q3: Union area (ground covered by at least one): {union_area:.2f} m2")

# Tree 00008100_0014f10e
t_14 = park[park['gisid'] == '00008100_0014f10e'].iloc[0]
d_14 = t_14['kronedurch']
r_14 = d_14 / 2.0
disc_area_14 = math.pi * (r_14 ** 2)
print(f"Q2: Tree 00008100_0014f10e diam={d_14} m -> disc area: {disc_area_14:.2f} m2 (buffer area={p1.buffer(r_14).area:.2f} m2)")

# =========================================================================
# Case 4: berlin-dates-and-measurement-units (4 Qs)
# =========================================================================
print("\n" + "="*50 + "\nCASE: berlin-dates-and-measurement-units\n" + "="*50)

# Convert numeric columns safely
for col in ['pflanzjahr', 'standalter', 'kronedurch', 'baumhoehe', 'stammumfg']:
    park[col] = pd.to_numeric(park[col], errors='coerce')
    street[col] = pd.to_numeric(street[col], errors='coerce')

# Q1 & Q2: park tree 00008100_0014f10e stammumfg
t_14 = park[park['gisid'] == '00008100_0014f10e'].iloc[0]
stamm_14 = t_14['stammumfg'] # circumference in cm
diam_cm_14 = stamm_14 / math.pi
print(f"Q1: stammumfg={stamm_14} cm -> diameter: {diam_cm_14:.2f} cm")
print(f"Q2: stammumfg is trunk circumference in centimetres. Value in metres is {stamm_14 / 100.0:.2f} m (1.00 m).")

# Q3: compare stored age with 2026 minus planting year
both_present = park[park['standalter'].notna() & park['pflanzjahr'].notna() & (park['pflanzjahr'] > 0)]
diff_age = both_present['standalter'] != (2026 - both_present['pflanzjahr'])
print(f"Q3: Park records with both fields: {len(both_present)}, Disagreeing: {diff_age.sum()}")

# Q4: percentage planted 2020 through 2025 inclusive
combined_df = pd.concat([park, street])
known_plant = combined_df[combined_df['pflanzjahr'].notna() & (combined_df['pflanzjahr'] > 0)]
p_2020_2025 = known_plant[(known_plant['pflanzjahr'] >= 2020) & (known_plant['pflanzjahr'] <= 2025)]
pct_plant = (len(p_2020_2025) / len(known_plant)) * 100.0
print(f"Q4: Planted 2020-2025: {len(p_2020_2025)} / {len(known_plant)} ({pct_plant:.2f}%)")

# =========================================================================
# Case 5: berlin-identity-and-provenance (4 Qs)
# =========================================================================
print("\n" + "="*50 + "\nCASE: berlin-identity-and-provenance\n" + "="*50)

# Q1: owner label
combined_owner = pd.concat([park['eigentuemer'], street['eigentuemer']])
print("Q1: Owner value counts:\n", combined_owner.value_counts(dropna=False))

# Q2: timestamp difference
# 13:02:07.609+01:00 vs 12:02:07.655Z
# 13:02:07.609+01:00 is exactly 12:02:07.609 UTC!
# Separation: 12:02:07.655 - 12:02:07.609 = 0.046 seconds!
print(f"Q2: Timestamp separation: 0.046 seconds (13:02:07.609+01:00 is 12:02:07.609Z, difference is 0.046 s)")

# Q3: fid join
print("Q3: fid is arbitrary layer-local sequence ID in GeoPackage, matching fid values do not identify the same tree.")

# Q4: standortnr count for '7'
park_7 = (park['standortnr'].astype(str) == '7').sum()
street_7 = (street['standortnr'].astype(str) == '7').sum()
print(f"Q4: Park standortnr == '7': {park_7}, Street: {street_7}. Technical key is gisid (or gml:id).")

# =========================================================================
# Case 6: berlin-missing-and-zero-values (4 Qs)
# =========================================================================
print("\n" + "="*50 + "\nCASE: berlin-missing-and-zero-values\n" + "="*50)

# Q1: German genus null vs Latin genus null
de_genus_null = combined_df['gattung_deutsch'].isna().sum()
lat_genus_null = combined_df['gattung'].isna().sum()
print(f"Q1: German genus null: {de_genus_null}, Latin genus null: {lat_genus_null}")

# Q2: Record with crown diameter and tree height both zero
zero_both = combined_df[(combined_df['kronedurch'] == 0) & (combined_df['baumhoehe'] == 0)]
print(f"Q2: Record with both zero: {len(zero_both)} -> gisid: {zero_both['gisid'].tolist()}")

# Q3: No planting year vs no stored age
no_plant = combined_df['pflanzjahr'].isna() | (combined_df['pflanzjahr'] == 0)
no_age = combined_df['standalter'].isna() | (combined_df['standalter'] == 0)
print(f"Q3: No planting year: {no_plant.sum()}, No stored age: {no_age.sum()}")

# Q4: Missing planting year but has age value
missing_yr_has_age = combined_df[no_plant & ~no_age]
print(f"Q4: Missing planting year but has age: {len(missing_yr_has_age)}")

# =========================================================================
# Case 7: berlin-projected-geometry (4 Qs)
# =========================================================================
print("\n" + "="*50 + "\nCASE: berlin-projected-geometry\n" + "="*50)

# Q1: Trees within 20 m of 00008100_0014f10e
pt_14 = t_14.geometry
combined_pts = pd.concat([park.geometry, street.geometry])
dists_to_14 = combined_pts.distance(pt_14)
within_20 = (dists_to_14 <= 20.0).sum()
print(f"Q1: Trees within 20 m of 00008100_0014f10e (inclusive): {within_20}")

# Q2: Crown overlap of 00008100_00229d31 (park) and 00008100_0015058f (street)
t_park_22 = park[park['gisid'] == '00008100_00229d31'].iloc[0]
t_st_15 = street[street['gisid'] == '00008100_0015058f'].iloc[0]
d_p22 = t_park_22['kronedurch']
d_s15 = t_st_15['kronedurch']
r_p22 = d_p22 / 2.0
r_s15 = d_s15 / 2.0
centre_dist_p22_s15 = t_park_22.geometry.distance(t_st_15.geometry)
gap = centre_dist_p22_s15 - (r_p22 + r_s15)
print(f"Q2: p22 r={r_p22}, s15 r={r_s15}, centre dist={centre_dist_p22_s15:.2f} m -> gap={gap:.2f} m, overlap={gap < 0}")

# Q3: Smallest planar centre-to-centre distance between positive-crown park tree and street tree
park_pos = park[park['kronedurch'] > 0]
street_pos = street[street['kronedurch'] > 0]
min_dist = 999999.0
min_pair = None
for idx_p, rp in park_pos.iterrows():
    for idx_s, rs in street_pos.iterrows():
        d = rp.geometry.distance(rs.geometry)
        if d < min_dist:
            min_dist = d
            min_pair = (rp['gisid'], rs['gisid'], d)
print(f"Q3: Smallest park-to-street distance: {min_pair[0]} and {min_pair[1]} at {min_pair[2]:.2f} m")

# Q4: CRS and WGS84 coordinates of 00008100_0014f10e
transformer = Transformer.from_crs("EPSG:25833", "EPSG:4326", always_xy=True)
lon, lat = transformer.transform(pt_14.x, pt_14.y)
print(f"Q4: Native CRS: EPSG:25833. WGS84: lon={lon:.6f}, lat={lat:.6f}")
