#!/usr/bin/env python3
import json
import geopandas as gpd
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
records_p = PROJECT_ROOT / "sources/SRC_c49f7085fa41__Records.json"
details_p = PROJECT_ROOT / "sources/SRC_73c107c36dd2__BuildingDetails.json"
geojson_p = PROJECT_ROOT / "sources/SRC_19befa46a111__Buildings.geojson"
collection_p = PROJECT_ROOT / "sources/SRC_4d411f4ccabb__Collection.json"

with open(collection_p) as f:
    coll = json.load(f)
    print("Collection:", coll)

with open(records_p) as f:
    recs = json.load(f)
    print(f"Total records in Records.json: {len(recs)}")

with open(details_p) as f:
    details = json.load(f)
    print(f"Total records in BuildingDetails.json: {len(details)}")

gdf = gpd.read_file(geojson_p)
print(f"Total features in Buildings.geojson: {len(gdf)}")
print("GeoJSON columns:", list(gdf.columns))
print("GeoJSON crs:", gdf.crs)
