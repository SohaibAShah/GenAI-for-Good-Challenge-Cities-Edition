import json
import geopandas as gpd
import pandas as pd
import numpy as np

print("Running remaining calculations...")
reg = gpd.read_file('sources/SRC_6d18ee871a91__register.geojson')
inv = gpd.read_file('sources/SRC_2af3e1e5670c__inventory.geojson')
pos = gpd.read_file('sources/SRC_277c7db645d0__position-symbol-view.geojson')

# 1. Cross-source string audit
bnum_reg = set(reg['baumnummer'].dropna().astype(str).str.strip())
inv_bk = inv[inv['baumnummer'].astype(str).str.startswith('BK_')]
inv_bk_keys = set(inv_bk['baumnummer'].astype(str).str[3:].str.strip())

common = bnum_reg.intersection(inv_bk_keys)
only_reg = bnum_reg - inv_bk_keys
only_inv = inv_bk_keys - bnum_reg

print(f"Total register baumnummer: {len(bnum_reg)}")
print(f"Total inventory BK_ stripped: {len(inv_bk_keys)}")
print(f"Common keys (in both): {len(common)}")
print(f"Only in register: {len(only_reg)}")
print(f"Only in inventory BK_: {len(only_inv)}")

# 2. Position symbol circles
pos_2056 = pos.to_crs(epsg=2056)
for i in range(5):
    geom = pos_2056.geometry.iloc[i]
    print(f"Feature {i} type: {geom.geom_type}, area: {geom.area:.6f}, bounds: {geom.bounds}")
    # check min/max radius from centroid
    centroid = geom.centroid
    coords = geom.geoms[0].exterior.coords if geom.geom_type == 'MultiPolygon' else geom.exterior.coords
    dists = [np.sqrt((x - centroid.x)**2 + (y - centroid.y)**2) for x, y in coords]
    print(f"  Radius min: {min(dists):.4f}, max: {max(dists):.4f}, mean: {np.mean(dists):.4f}")

# 3. Register kronendurchmesser
print("\nKronendurchmesser value counts in register:")
print(reg['kronendurchmesser'].value_counts(dropna=False).head(15))
print("Kronendurchmesser description / stats:")
print(reg['kronendurchmesser'].describe())

# 4. Check objectid 1 in crown drawing vs register
crown = gpd.read_file('sources/SRC_abecc73b3d4f__crown-drawing-view.geojson')
print("\nCrown objectid 1:")
c1 = crown[crown['objectid'] == 1].iloc[0]
print(f"Crown oid 1: baumnummer={c1.get('baumnummer')}, objid={c1.get('objid')}")
r1 = reg[reg['objectid'] == 1].iloc[0]
print(f"Reg oid 1: baumnummer={r1.get('baumnummer')}, objid={r1.get('objid', None)}")
print(f"Is match valid? c1.baumnummer={c1.get('baumnummer')} vs r1.baumnummer={r1.get('baumnummer')}")
