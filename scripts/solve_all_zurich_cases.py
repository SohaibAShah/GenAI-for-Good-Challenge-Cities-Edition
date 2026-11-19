import json
import geopandas as gpd
import pandas as pd
import numpy as np
from shapely.geometry import Point
from pathlib import Path

print("Loading sources...")
reg = gpd.read_file('sources/SRC_6d18ee871a91__register.geojson')
inv = gpd.read_file('sources/SRC_2af3e1e5670c__inventory.geojson')
crown = gpd.read_file('sources/SRC_abecc73b3d4f__crown-drawing-view.geojson')
pos = gpd.read_file('sources/SRC_277c7db645d0__position-symbol-view.geojson')
parts = gpd.read_file('sources/SRC_3f651df50a11__tree-parts-view.geojson')

with open('sources/SRC_9695810b87c3__inventory-metadata.json') as f:
    inv_meta = json.load(f)
with open('sources/SRC_a906ac21f742__register-metadata.json') as f:
    reg_meta = json.load(f)

print("="*60)
print("1. COVERAGE AND TIME")
print(f"Register count: {len(reg)}, Inventory count: {len(inv)}")
print("Register dateLastUpdated:", reg_meta['result'].get('dateLastUpdated'))
print("Inventory dateLastUpdated:", inv_meta['result'].get('dateLastUpdated'))

# Check input years in inventory metadata or fields
for k, v in inv_meta['result'].items():
    if any(y in str(v) for y in ['201', '202']):
        print(f"Inv meta field {k}: {v}")

print("="*60)
print("2. CROSS-SOURCE RECORD LINKING")
# Q: remove leading BK_ from inventory IDs and compare with register baumnummer
# "How many keys occur only in the register and only in the inventory BK_ group?"
# "How many inventory IDs come from each of its BK_ and TLM3D_ namespaces?"
# "How many keys occur in both?"
id_col = [c for c in inv.columns if 'id' in c.lower()][0]
print(f"Inv ID col: {id_col}")
inv_bk = inv[inv[id_col].astype(str).str.startswith('BK_')].copy()
inv_tlm = inv[inv[id_col].astype(str).str.startswith('TLM3D_')].copy()
print(f"Inventory BK_ count: {len(inv_bk)}, TLM3D_ count: {len(inv_tlm)}, other: {len(inv) - len(inv_bk) - len(inv_tlm)}")

inv_bk_keys = set(inv_bk[id_col].astype(str).str[3:])
bnum_col = [c for c in reg.columns if 'baumnummer' in c.lower()][0]
print(f"Reg baumnummer col: {bnum_col}")
reg_keys = set(reg[bnum_col].dropna().astype(str).str.strip())

common_keys = inv_bk_keys.intersection(reg_keys)
only_reg = reg_keys - inv_bk_keys
only_inv_bk = inv_bk_keys - reg_keys
print(f"Keys in both: {len(common_keys)}")
print(f"Keys only in register: {len(only_reg)}")
print(f"Keys only in inventory BK_: {len(only_inv_bk)}")

# Check objectid 1 in crown drawing vs register
print("\nCheck objectid 1 in crown drawing vs register:")
oid_col_crown = [c for c in crown.columns if 'objectid' in c.lower()][0]
oid_col_reg = [c for c in reg.columns if 'objectid' in c.lower()][0]
print("Crown row objectid 1:", crown[crown[oid_col_crown] == 1].drop(columns='geometry').to_dict('records'))
print("Reg row objectid 1:", reg[reg[oid_col_reg] == 1].drop(columns='geometry').to_dict('records'))

print("="*60)
print("3. DRAWING ANALYSIS")
# Compare supplied crown footprints for SE-5521, WO-5718 and WD-6294
# "Which tree's geometry fails, and should we quietly drop that row to return an area?"
print("Crown features count:", len(crown))
print("Crown CRS:", crown.crs)
# Reproject to EPSG:2056
crown_2056 = crown.to_crs(epsg=2056)
for idx, row in crown_2056.iterrows():
    geom = row.geometry
    if not geom.is_valid:
        print(f"Invalid geometry row {idx}: {row.get('baumnummer', row.get('id', ''))}, valid: {geom.is_valid}, reason: {geom.is_valid}")
        # print all fields
        print(dict(row))

for target in ['SE-5521', 'WO-5718', 'WD-6294']:
    match = crown_2056[crown_2056.astype(str).apply(lambda r: r.str.contains(target)).any(axis=1)]
    if len(match) > 0:
        area = match.geometry.iloc[0].area
        print(f"Target {target}: area = {area:.6f} m^2 (rounded {area:.2f})")

print("="*60)
print("4. GEOMETRY AND SOURCE MEANING")
print("geometrie_gdo values in reg:", reg['geometrie_gdo'].isna().sum(), "empty /", len(reg))
print("geometry column in reg:", reg.geometry.head())
# "How many register locations are marked Unbekannte Qualität?"
for c in reg.columns:
    if reg[c].dtype == 'object':
        matches = reg[c].astype(str).str.contains('Unbekannte', case=False, na=False)
        if matches.sum() > 0:
            print(f"Col {c} has {matches.sum()} 'Unbekannte' matches. Value counts:")
            print(reg[c].value_counts())

# Position drawing little circles
print("Position symbol features:", len(pos))
print("Position symbol geometry types:", pos.geometry.geom_type.value_counts())
print("Position symbol columns:", pos.columns.tolist())
print(pos.head(3))

print("="*60)
print("5. HYPOTHETICAL NEIGHBOURHOOD")
# Around WD-10651 within 75 m in EPSG:2056
# Register:
reg_2056 = reg.to_crs(epsg=2056)
anchor_reg = reg_2056[reg_2056[bnum_col] == 'WD-10651']
print(f"Anchor WD-10651 found in reg: {len(anchor_reg)}")
if len(anchor_reg) > 0:
    anchor_geom = anchor_reg.geometry.iloc[0]
    print(f"Anchor coords (2056): {anchor_geom.x}, {anchor_geom.y}")
    dists = reg_2056.geometry.distance(anchor_geom)
    within_75 = reg_2056[dists <= 75.0]
    print(f"Total reg records within 75m (including anchor): {len(within_75)}")
    # check planting year
    py_col = [c for c in reg.columns if 'pflanz' in c.lower() or 'jahr' in c.lower()][0]
    print(f"Reg planting year col: {py_col}")
    # planting year >= 2000
    py_numeric = pd.to_numeric(within_75[py_col], errors='coerce')
    ge_2000 = (py_numeric >= 2000).sum()
    pct = (ge_2000 / len(within_75)) * 100.0
    print(f"Count planting year >= 2000: {ge_2000} / {len(within_75)} ({pct:.2f}%)")
    # nearest other register entry
    dists_no_anchor = dists[reg_2056[bnum_col] != 'WD-10651']
    nearest_idx = dists_no_anchor.idxmin()
    nearest_dist = dists_no_anchor.min()
    nearest_bnum = reg_2056.loc[nearest_idx, bnum_col]
    print(f"Nearest other register entry: {nearest_bnum} at distance {nearest_dist:.2f} m (unrounded {nearest_dist:.6f})")

print("="*60)
print("6. IRCHEL COHORT")
# strasse is exactly 'Uni Irchel, Winterthurerstr. 190'
str_col = [c for c in reg.columns if 'strasse' in c.lower()][0]
print(f"Strasse col: {str_col}")
irchel = reg[reg[str_col] == 'Uni Irchel, Winterthurerstr. 190']
print(f"Total Irchel records: {len(irchel)}")
py_irchel = irchel[py_col]
py_no_year = py_irchel.isna() | (py_irchel.astype(str).str.strip().isin(['', '0', 'nan', 'None']))
print(f"Irchel no planting year: {py_no_year.sum()} / {len(irchel)}")
# most common native genus
genus_col = [c for c in reg.columns if 'gattung' in c.lower() or 'genus' in c.lower() or 'art' in c.lower()]
print(f"Possible genus cols: {genus_col}")
for gc in genus_col:
    print(f"Value counts for {gc}:")
    print(irchel[gc].value_counts().head(5))

# planting year >= 2000 share among known
irchel_known = irchel[~py_no_year]
irchel_py_num = pd.to_numeric(irchel_known[py_col], errors='coerce')
irchel_ge_2000 = (irchel_py_num >= 2000).sum()
print(f"Irchel known planting years: {len(irchel_known)}, >= 2000: {irchel_ge_2000}, share: {irchel_ge_2000 / len(irchel_known) * 100:.2f}% ({irchel_ge_2000}/{len(irchel_known)})")

print("="*60)
print("7. THREE-DIMENSIONAL REPRESENTATION")
print("Tree parts features count:", len(parts))
print("Tree parts columns:", parts.columns.tolist())
print(parts.head(3))
# Features having 'Stamm'
for c in parts.columns:
    if parts[c].dtype == 'object':
        matches = parts[c].astype(str).str.contains('Stamm', case=False, na=False)
        if matches.sum() > 0:
            print(f"Tree parts col {c} has {matches.sum()} 'Stamm' matches. Total rows: {len(parts)}")
            print(parts[c].value_counts())

# BK_WD-10651 in tree parts:
wd_part = parts[parts.astype(str).apply(lambda r: r.str.contains('WD-10651')).any(axis=1)]
print(f"WD-10651 in parts count: {len(wd_part)}")
if len(wd_part) > 0:
    for idx, row in wd_part.iterrows():
        geom = row.geometry
        print(f"Geometry type: {geom.geom_type}")
        # Extract z coordinates
        coords = np.array(geom.exterior.coords) if hasattr(geom, 'exterior') else np.array(geom.coords)
        if coords.shape[1] >= 3:
            z_vals = coords[:, 2]
            z_span = z_vals.max() - z_vals.min()
            print(f"Z span: {z_vals.max()} - {z_vals.min()} = {z_span:.2f} m")
    # Compare with whole-tree height attribute in inventory / register
    wd_inv = inv[inv[id_col].astype(str).str.contains('WD-10651')]
    if len(wd_inv) > 0:
        print("Inv row for WD-10651:", wd_inv.drop(columns='geometry').to_dict('records'))
