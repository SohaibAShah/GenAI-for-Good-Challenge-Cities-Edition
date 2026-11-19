#!/usr/bin/env python3
import json
import geopandas as gpd
import pandas as pd
from shapely.geometry import Point, Polygon
from pyproj import Transformer

with open("sources/SRC_c49f7085fa41__Records.json") as f:
    records = json.load(f)

gdf = gpd.read_file("sources/SRC_19befa46a111__Buildings.geojson")
gdf_2154 = gdf.to_crs("EPSG:2154")
rec_by_id = {r["rnb_id"]: r for r in records}

poly_bldgs = []
for idx, row in gdf_2154.iterrows():
    geom = row["geometry"]
    if geom.geom_type in ["Polygon", "MultiPolygon"]:
        poly_bldgs.append((row["rnb_id"], geom.area))

tot_poly_area = sum(x[1] for x in poly_bldgs)
mean_poly_area = tot_poly_area / len(poly_bldgs)
tot_hectares = tot_poly_area / 10000.0
print(f"Total measurable footprint area: {tot_poly_area:.2f} m2 = {tot_hectares:.5f} hectares")

print("\n=== CASE: rnb-inspection-geography ===")
transformer = Transformer.from_crs("EPSG:4326", "EPSG:2154", always_xy=True)
cg_pt = rec_by_id["CG81TDJ17AXG"]["point"]["coordinates"]
cg_x, cg_y = transformer.transform(cg_pt[0], cg_pt[1])

markers_2154 = {}
for r in records:
    pt = r["point"]["coordinates"]
    mx, my = transformer.transform(pt[0], pt[1])
    markers_2154[r["rnb_id"]] = (mx, my)

within_400 = []
distances_from_cg = []
for rid, (mx, my) in markers_2154.items():
    if rid == "CG81TDJ17AXG": continue
    dist = ((mx - cg_x)**2 + (my - cg_y)**2)**0.5
    distances_from_cg.append((rid, dist))
    if dist <= 400.0:
        within_400.append((rid, dist))

within_400.sort(key=lambda x: x[1])
distances_from_cg.sort(key=lambda x: x[1])
print(f"Markers within 400m of CG81TDJ17AXG: count={len(within_400)} -> {within_400}")
print(f"Closest marker to CG81TDJ17AXG: {distances_from_cg[0][0]} at {distances_from_cg[0][1]:.2f} m")

f4_pt = markers_2154["F4MYKX9KMHRT"]
cg_f4_marker_dist = ((f4_pt[0] - cg_x)**2 + (f4_pt[1] - cg_y)**2)**0.5
cg_geom = gdf_2154[gdf_2154["rnb_id"] == "CG81TDJ17AXG"]["geometry"].iloc[0]
f4_geom = gdf_2154[gdf_2154["rnb_id"] == "F4MYKX9KMHRT"]["geometry"].iloc[0]
geom_gap = cg_geom.distance(f4_geom)
print(f"CG81TDJ17AXG vs F4MYKX9KMHRT: marker distance={cg_f4_marker_dist:.2f} m, geometry shortest gap={geom_gap:.2f} m")

b1_dreve = "SDDFJ7GK1S2X"
b2_dreve = "9WPKDNWAN51G"
pt1 = markers_2154[b1_dreve]
pt2 = markers_2154[b2_dreve]
dist_dreve = ((pt1[0] - pt2[0])**2 + (pt1[1] - pt2[1])**2)**0.5
g1_dreve = gdf_2154[gdf_2154["rnb_id"] == b1_dreve]["geometry"].iloc[0]
g2_dreve = gdf_2154[gdf_2154["rnb_id"] == b2_dreve]["geometry"].iloc[0]
overlap_dreve = g1_dreve.intersection(g2_dreve).area
print(f"59 Rue de la Drève buildings ({b1_dreve} and {b2_dreve}): marker distance={dist_dreve:.2f} m, footprint overlap={overlap_dreve:.2f} m2")
