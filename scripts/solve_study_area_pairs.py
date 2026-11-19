import geopandas as gpd
import pandas as pd
import rasterio
from rasterio.mask import mask
import numpy as np
from itertools import combinations
from shapely.ops import unary_union

# Load costs and geojson
costs_df = pd.read_csv("sources/SRC_f717c60ec3d8__AuditCosts.csv")
gdf = gpd.read_file("sources/SRC_157f7bbe36d1__StudyAreas.geojson")

# Merge on id/feature_id
merged = gdf.merge(costs_df, left_on='id', right_on='feature_id')
print("Merged areas and costs:")
for _, r in merged.iterrows():
    print(f"  {r['name']}: Cost = {r['hypothetical_audit_cost_units']:.2f}")

# Q2: North quay and Eastern blocks
nq = merged[merged['name'].str.contains('North quay')].iloc[0]
eb = merged[merged['name'].str.contains('Eastern blocks')].iloc[0]
pair_cost = nq['hypothetical_audit_cost_units'] + eb['hypothetical_audit_cost_units']
budget = 23000.0
diff = pair_cost - budget
print(f"\nNorth Quay + Eastern Blocks Cost: {pair_cost:.2f}")
print(f"Budget: {budget:.2f}, Difference: {diff:.2f} ({'OVER' if diff > 0 else 'UNDER'})")

# Now load surface.tif (DSM) and terrain.tif (DTM)
with rasterio.open("sources/SRC_6341327af7f5__surface.tif") as src_dsm:
    dsm = src_dsm.read(1).astype(np.float64)
    dsm_transform = src_dsm.transform
    dsm_crs = src_dsm.crs
    dsm_nodata = src_dsm.nodata

with rasterio.open("sources/SRC_d6fbb6c886a0__terrain.tif") as src_dtm:
    dtm = src_dtm.read(1).astype(np.float64)
    dtm_nodata = src_dtm.nodata

# Valid pixel mask
valid_mask = (dsm != dsm_nodata) & (dtm != dtm_nodata) & (~np.isnan(dsm)) & (~np.isnan(dtm))
raw_diff = np.where(valid_mask, dsm - dtm, np.nan)
qualifying_pixels = (raw_diff >= 6.0)

# Cell area: 0.25 m x 0.25 m = 0.0625 m²
cell_area = 0.25 * 0.25

print(f"\nTotal qualifying pixels in raster: {np.sum(qualifying_pixels):,}")

# Function to get raster mask for a geometry
from rasterio.features import geometry_mask

results = []
for (idx1, r1), (idx2, r2) in combinations(merged.iterrows(), 2):
    cost = r1['hypothetical_audit_cost_units'] + r2['hypothetical_audit_cost_units']
    fits_budget = (cost <= budget)
    
    # Union geometry
    u_geom = unary_union([r1['geometry'], r2['geometry']])
    
    # Mask: geometry_mask returns True for pixels OUTSIDE geometry (all_touched=False means centre inside)
    # Analysis.md: "Include a pixel when its centre is on or inside the selected polygon, excluding hole interiors."
    inside_mask = ~geometry_mask([u_geom], out_shape=dsm.shape, transform=dsm_transform, all_touched=False)
    
    # Selected qualifying pixels
    sel_qual = inside_mask & qualifying_pixels
    count_qual = np.sum(sel_qual)
    area_qual = count_qual * cell_area
    
    results.append({
        'pair': f"{r1['name']} + {r2['name']}",
        'name1': r1['name'],
        'name2': r2['name'],
        'cost': cost,
        'fits': fits_budget,
        'qual_pixels': count_qual,
        'qual_area_m2': area_qual
    })

res_df = pd.DataFrame(results)
print("\nAll pairs fitting budget (sorted by qualifying area descending):")
fitting = res_df[res_df['fits']].sort_values(by='qual_area_m2', ascending=False)
print(fitting[['pair', 'cost', 'qual_pixels', 'qual_area_m2']])
