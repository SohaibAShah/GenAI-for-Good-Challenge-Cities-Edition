import geopandas as gpd
import pandas as pd
import rasterio
from rasterio.features import geometry_mask
import numpy as np
import laspy
from shapely.geometry import Point
from shapely.ops import unary_union

print("Loading GeoJSON and Rasters...")
gdf = gpd.read_file("sources/SRC_157f7bbe36d1__StudyAreas.geojson")

with rasterio.open("sources/SRC_6341327af7f5__surface.tif") as src_dsm:
    dsm = src_dsm.read(1).astype(np.float64)
    dsm_transform = src_dsm.transform
    dsm_nodata = src_dsm.nodata

with rasterio.open("sources/SRC_d6fbb6c886a0__terrain.tif") as src_dtm:
    dtm = src_dtm.read(1).astype(np.float64)
    dtm_nodata = src_dtm.nodata

# Cell area
cell_w = abs(dsm_transform[0])
cell_h = abs(dsm_transform[4])
cell_area = cell_w * cell_h
print(f"Cell dimensions: {cell_w}m x {cell_h}m, Area: {cell_area} m²")

valid_mask = (dsm != dsm_nodata) & (dtm != dtm_nodata) & (~np.isnan(dsm)) & (~np.isnan(dtm))
raw_diff = np.where(valid_mask, dsm - dtm, np.nan)

# Compute per study area stats
stats = {}
for idx, r in gdf.iterrows():
    name = r['name']
    geom = r['geometry']
    poly_area = geom.area
    
    # Raster mask (centre inside)
    inside = ~geometry_mask([geom], out_shape=dsm.shape, transform=dsm_transform, all_touched=False)
    sel_valid = inside & valid_mask
    sel_pixels = np.sum(sel_valid)
    support_area = sel_pixels * cell_area
    
    vals = raw_diff[sel_valid]
    raw_mean = np.mean(vals)
    
    # Admissibility filter: 0 <= raw_diff <= 30
    admissible_vals = vals[(vals >= 0.0) & (vals <= 30.0)]
    admissible_mean = np.mean(admissible_vals)
    admissible_p95 = np.percentile(admissible_vals, 95, method="linear")
    
    # Raw >= 6m
    qual_6m = vals[vals >= 6.0]
    qual_count = len(qual_6m)
    qual_area = qual_count * cell_area
    qual_share = (qual_count / sel_pixels) * 100.0 if sel_pixels > 0 else 0.0
    
    stats[name] = {
        'geom': geom,
        'poly_area': poly_area,
        'sel_pixels': sel_pixels,
        'support_area': support_area,
        'raw_mean': raw_mean,
        'admissible_mean': admissible_mean,
        'diff_mean': raw_mean - admissible_mean,
        'admissible_p95': admissible_p95,
        'qual_count': qual_count,
        'qual_area': qual_area,
        'qual_share': qual_share
    }

print("\n--- Summary of Study Areas ---")
for name, s in stats.items():
    print(f"\n{name}:")
    print(f"  Polygon Area: {s['poly_area']:.2f} m², Support Area: {s['support_area']:.2f} m², Diff: {abs(s['poly_area'] - s['support_area']):.2f} m²")
    print(f"  Raw Mean: {s['raw_mean']:.4f} m, Admissible Mean: {s['admissible_mean']:.4f} m, Diff: {s['diff_mean']:.4f} m")
    print(f"  Admissible p95: {s['admissible_p95']:.4f} m")
    print(f"  >= 6m Area: {s['qual_area']:.2f} m², Share: {s['qual_share']:.2f}%")

# Union of North quay and Inspection corridor
nq_geom = stats['North quay study']['geom']
ic_geom = stats['Inspection corridor']['geom']
u_geom = unary_union([nq_geom, ic_geom])
u_inside = ~geometry_mask([u_geom], out_shape=dsm.shape, transform=dsm_transform, all_touched=False)
u_qual = u_inside & valid_mask & (raw_diff >= 6.0)
u_qual_area = np.sum(u_qual) * cell_area
nq_qual_area = stats['North quay study']['qual_area']
ic_qual_area = stats['Inspection corridor']['qual_area']
naive_sum = nq_qual_area + ic_qual_area
double_count = naive_sum - u_qual_area

print("\n--- North Quay + Inspection Corridor Union ---")
print(f"  Naive sum: {naive_sum:.2f} m²")
print(f"  Correct union: {u_qual_area:.2f} m²")
print(f"  Double counted: {double_count:.2f} m²")

# Now let's analyze the LAZ point cloud
print("\nLoading LAZ point cloud...")
with laspy.open("sources/SRC_f0fbee606ae6__survey.laz") as f:
    las = f.read()

print(f"Total points in LAZ: {len(las.x):,}")
x_pts = np.array(las.x)
y_pts = np.array(las.y)
class_pts = np.array(las.classification)

# Check points in North quay, Harbour-crossing, Northern pocket
from shapely import vectorized

for check_name in ['North quay study', 'Harbour-crossing study', 'Northern pocket study']:
    geom = stats[check_name]['geom']
    # vectorized contains
    in_poly = vectorized.contains(geom, x_pts, y_pts)
    sel_classes = class_pts[in_poly]
    tot_pts = len(sel_classes)
    c2 = np.sum(sel_classes == 2)
    c9 = np.sum(sel_classes == 9)
    print(f"\n{check_name} Points:")
    print(f"  Total points: {tot_pts:,}")
    print(f"  Class 2 (ground): {c2:,} ({(c2/tot_pts)*100:.2f}%)")
    print(f"  Class 9 (water): {c9:,}")
