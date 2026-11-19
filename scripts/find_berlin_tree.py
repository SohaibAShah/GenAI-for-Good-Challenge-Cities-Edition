import geopandas as gpd

gdf = gpd.read_file('sources/SRC_532eef0afda1__anlagenbaeume.geojson')
print(f"Anlagenbaeume features: {len(gdf)}")
match_tree = None
for idx, row in gdf.iterrows():
    row_str = " ".join([str(v) for v in row.values])
    if "00008100_0022a4bf" in row_str:
        match_tree = row
        break

if match_tree is not None:
    print("Found in anlagenbaeume:")
    for k, v in match_tree.items():
        if k != 'geometry':
            print(f"  {k}: {v}")
else:
    print("Not found in anlagenbaeume either, searching raw files...")
