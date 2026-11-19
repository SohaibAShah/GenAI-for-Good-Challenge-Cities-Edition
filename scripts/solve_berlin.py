import json
import geopandas as gpd
import pandas as pd

gdf = gpd.read_file('sources/SRC_ec49599c7cc8__strassenbaeume.geojson')
print(f"Total features: {len(gdf)}")
print("Columns:", gdf.columns.tolist())

# Q1: [0193ab0c-74a8-402c-9ade-314c7b6d27ea]
# streets with at least ten returned street-tree records and a Tilia share no higher than 50%.
# Which eligible street has the highest Tilia share? Include ties, and give each winning numerator, denominator and percentage.
print("\n--- Q1: Tilia share <= 50% ---")
# Check columns for street name and genus
street_col = 'strname'
genus_col = ['gattung', 'gattung_deutsch']
print(f"Street col: {street_col}, Genus cols: {genus_col}")

# Check value counts of street
street_counts = gdf[street_col].value_counts()
eligible_streets = street_counts[street_counts >= 10].index.tolist()
print(f"Streets with >= 10 records: {len(eligible_streets)}")

results = []
for st in eligible_streets:
    sub = gdf[gdf[street_col] == st]
    tot = len(sub)
    # Tilia count across genus cols
    tilia_count = 0
    for gc in genus_col:
        tilia_count = sum(sub[gc].astype(str).str.contains('tilia', case=False, na=False))
        if tilia_count > 0: break
    share = (tilia_count / tot) * 100.0
    if share <= 50.0 and tilia_count > 0:
        results.append((st, tilia_count, tot, share))

results.sort(key=lambda x: x[3], reverse=True)
print("Top streets with Tilia share <= 50%:")
for r in results[:10]:
    print(f"  {r[0]}: {r[1]}/{r[2]} ({r[3]:.2f}%)")

# Q3: [41f0526b-765c-4914-8059-b8c09d1561f6]
# Which named street has the most street-tree records in this supplied extract?
# Give the count and say whether it is a whole-street Berlin inventory total.
print("\n--- Q3: Named street with most records ---")
top_street = street_counts.index[0]
top_count = street_counts.iloc[0]
print(f"Top street: {top_street} with {top_count} records")
print(f"Top 5 streets:\n{street_counts.head(5)}")

# Q4: [90267fa9-7b1f-4c84-b5d3-37986bb3fd53]
# The German genus label is blank for tree 00008100_0022a4bf. Does the native record still identify its Latin genus, and what is it?
print("\n--- Q4: Tree 00008100_0022a4bf ---")
id_cols = [c for c in gdf.columns if 'id' in c.lower() or 'gml' in c.lower()]
print("ID cols:", id_cols)
match_tree = None
for idx, row in gdf.iterrows():
    row_str = " ".join([str(v) for v in row.values])
    if "00008100_0022a4bf" in row_str:
        match_tree = row
        break

if match_tree is not None:
    print("Found tree:")
    for k, v in match_tree.items():
        if k != 'geometry':
            print(f"  {k}: {v}")
else:
    print("Tree not found directly, checking other files or exact match...")
