import geopandas as gpd
import pandas as pd
import json

# Check AuditCosts.csv
costs = pd.read_csv("sources/SRC_f717c60ec3d8__AuditCosts.csv")
print("--- AuditCosts.csv ---")
print(costs)

# Check Analysis.md for study areas
with open("sources/SRC_4d4d5999b8ba__Analysis.md", "r") as f:
    print("\n--- Analysis.md ---")
    print(f.read())

# Check StudyAreas.geojson
gdf = gpd.read_file("sources/SRC_157f7bbe36d1__StudyAreas.geojson")
print("\n--- StudyAreas.geojson ---")
print(gdf[['name', 'geometry']])
for idx, r in gdf.iterrows():
    print(f"{r['name']}: Area = {r['geometry'].area:,.2f} m² ({r['geometry'].area / 10000:.2f} ha)")
