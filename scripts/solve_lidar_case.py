import json
import geopandas as gpd
import rasterio
from rasterio.mask import mask
import numpy as np
from shapely.geometry import shape, Polygon, MultiPolygon
import laspy

# Load StudyAreas.geojson
with open('sources/SRC_157f7bbe36d1__StudyAreas.geojson') as f:
    study_areas = json.load(f)

eb_geom = None
for feat in study_areas['features']:
    if 'Eastern blocks' in feat['properties'].get('name', ''):
        eb_geom = shape(feat['geometry'])
        print("Found Eastern blocks feature:", feat['properties'])
        break

if eb_geom is None:
    for feat in study_areas['features']:
        print("Feature name:", feat['properties'].get('name'))
    raise ValueError("Eastern blocks not found!")

# Geometric area of Eastern blocks and hole
print(f"Eastern blocks net area: {eb_geom.area:.4f} m2")
# Find exterior and hole area
if eb_geom.geom_type == 'Polygon':
    ext_area = Polygon(eb_geom.exterior).area
    hole_area = ext_area - eb_geom.area
    print(f"Exterior area: {ext_area:.4f} m2, Hole area: {hole_area:.4f} m2")
elif eb_geom.geom_type == 'MultiPolygon':
    ext_area = sum(Polygon(p.exterior).area for p in eb_geom.geoms)
    hole_area = ext_area - eb_geom.area
    print(f"MultiPolygon Exterior: {ext_area:.4f} m2, Hole: {hole_area:.4f} m2")

# Open DSM and DTM
with rasterio.open('sources/SRC_6341327af7f5__surface.tif') as dsm_src, \
     rasterio.open('sources/SRC_d6fbb6c886a0__terrain.tif') as dtm_src:
    
    # Raster pixel dimensions
    px_w, px_h = dsm_src.res
    pixel_area = px_w * px_h
    print(f"Pixel resolution: {px_w} x {px_h}, pixel area: {pixel_area:.6f} m2")
    
    # Mask with hole respected
    dsm_masked, _ = mask(dsm_src, [eb_geom], crop=True, all_touched=False)
    dtm_masked, _ = mask(dtm_src, [eb_geom], crop=True, all_touched=False)
    
    dsm_data = dsm_masked[0].astype(np.float64)
    dtm_data = dtm_masked[0].astype(np.float64)
    
    valid_mask = (dsm_data != dsm_src.nodata) & (dtm_data != dtm_src.nodata) & ~np.isnan(dsm_data) & ~np.isnan(dtm_data)
    
    raw_diff = dsm_data[valid_mask] - dtm_data[valid_mask]
    print(f"Total valid pixels inside EB: {len(raw_diff)}, support area: {len(raw_diff) * pixel_area:.2f} m2")
    
    # Q1: raw height difference >= 6 m
    ge_6 = raw_diff >= 6.0
    area_ge_6 = np.sum(ge_6) * pixel_area
    print(f"Q1: Raw diff >= 6 m pixel count: {np.sum(ge_6)}, area: {area_ge_6:.2f} m2")
    
    # Q3: Raw max, fail admissibility rule (0 <= diff <= 30), p95 remaining
    raw_max = np.max(raw_diff)
    admissible = (raw_diff >= 0.0) & (raw_diff <= 30.0)
    fail_admiss = ~admissible
    num_fail = np.sum(fail_admiss)
    adm_diff = raw_diff[admissible]
    p95_adm = np.percentile(adm_diff, 95, method="linear")
    print(f"Q3: Raw max: {raw_max:.2f} m, fail admissibility: {num_fail} pixels, p95 admissible: {p95_adm:.2f} m")
    
    # Q4: With hole filled
    if eb_geom.geom_type == 'Polygon':
        filled_geom = Polygon(eb_geom.exterior)
    else:
        filled_geom = MultiPolygon([Polygon(p.exterior) for p in eb_geom.geoms])
        
    dsm_filled, _ = mask(dsm_src, [filled_geom], crop=True, all_touched=False)
    dtm_filled, _ = mask(dtm_src, [filled_geom], crop=True, all_touched=False)
    dsm_f = dsm_filled[0].astype(np.float64)
    dtm_f = dtm_filled[0].astype(np.float64)
    valid_f = (dsm_f != dsm_src.nodata) & (dtm_f != dtm_src.nodata) & ~np.isnan(dsm_f) & ~np.isnan(dtm_f)
    diff_f = dsm_f[valid_f] - dtm_f[valid_f]
    ge_6_f = diff_f >= 6.0
    area_ge_6_f = np.sum(ge_6_f) * pixel_area
    overstatement = area_ge_6_f - area_ge_6
    print(f"Q4: Geometric hole area: {hole_area:.2f} m2")
    print(f"Q4: Filled >= 6 m area: {area_ge_6_f:.2f} m2, overstatement: {overstatement:.2f} m2")

# Q2: LAZ point cloud code-2 point Z
print("\n--- Reading LAZ for code-2 point Z ---")
las = laspy.read('sources/SRC_f0fbee606ae6__survey.laz')
print(f"Total points: {len(las.points)}")
print("Classifications present:", np.unique(las.classification))

# Filter points inside Eastern blocks (with hole excluded)
points_x = las.x
points_y = las.y
points_z = las.z
points_c = las.classification

from shapely import contains_xy
pts_in_eb = contains_xy(eb_geom, points_x, points_y)
eb_pts_c = points_c[pts_in_eb]
eb_pts_z = points_z[pts_in_eb]

code2_z = eb_pts_z[eb_pts_c == 2]
print(f"Code-2 points in EB: {len(code2_z)}")
p95_code2_z = np.percentile(code2_z, 95, method="linear")
print(f"Q2: p95 code-2 point Z: {p95_code2_z:.2f} m")
print(f"Q2: p95 admissible raster diff: {p95_adm:.2f} m")
