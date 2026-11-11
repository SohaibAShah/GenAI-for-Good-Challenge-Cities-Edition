#!/usr/bin/env python3
import json
from pathlib import Path
from shapely.geometry import shape
import pyproj
from shapely.ops import transform

geojson_path = Path("/home/syed/PhD/Zindigi_Cities/sources/SRC_4b81bb5b1c48__zones-2026-06-23.geojson")
with open(geojson_path, "r", encoding="utf-8") as f:
    data = json.load(f)

for feat in data["features"]:
    props = feat.get("properties", {})
    if props.get("reference") == "1912/A1":
        geom = shape(feat["geometry"])
        # Transform WGS84 (EPSG:4326) to British National Grid (EPSG:27700)
        project = pyproj.Transformer.from_crs("EPSG:4326", "EPSG:27700", always_xy=True).transform
        geom_bng = transform(project, geom)
        area_m2 = geom_bng.area
        area_ha = area_m2 / 10000.0
        print(f"Zone 1912/A1:")
        print(f"  Area m2: {area_m2:.4f}")
        print(f"  Area ha: {area_ha:.4f}")
        print(f"  Rounded ha: {area_ha:.2f}")
