import json
import geopandas as gpd
import pandas as pd
import numpy as np

inv = gpd.read_file('sources/SRC_2af3e1e5670c__inventory.geojson')
print("Inventory columns:", inv.columns.tolist())
for c in inv.columns:
    sample_vals = inv[c].dropna().astype(str).head(5).tolist()
    print(f"  {c}: {sample_vals}")

# Check which column has BK_ and TLM3D_
for c in inv.columns:
    bk_m = inv[c].astype(str).str.startswith('BK_').sum()
    tlm_m = inv[c].astype(str).str.startswith('TLM3D_').sum()
    if bk_m > 0 or tlm_m > 0:
        print(f"Col '{c}' has BK_: {bk_m}, TLM3D_: {tlm_m}")

# Tree parts 3D Z coordinates
parts = gpd.read_file('sources/SRC_3f651df50a11__tree-parts-view.geojson')
print("\nTree parts columns:", parts.columns.tolist())
print("Tree parts tree parts values:", parts['baumteil'].value_counts())

wd_row = parts[parts.astype(str).apply(lambda r: r.str.contains('WD-10651')).any(axis=1)].iloc[0]
geom = wd_row.geometry
# Extract all Z coords from multipolygon
z_coords = []
for poly in geom.geoms:
    for pt in poly.exterior.coords:
        if len(pt) >= 3:
            z_coords.append(pt[2])
    for interior in poly.interiors:
        for pt in interior.coords:
            if len(pt) >= 3:
                z_coords.append(pt[2])

z_min = min(z_coords)
z_max = max(z_coords)
z_span = z_max - z_min
print(f"WD-10651 Stamm Z min: {z_min:.2f}, Z max: {z_max:.2f}, Z span: {z_span:.2f} m")
print(f"WD-10651 whole tree height attribute (hoehe_baum_total): {wd_row.get('hoehe_baum_total')}")

# Check circles in position-symbol-view
pos = gpd.read_file('sources/SRC_277c7db645d0__position-symbol-view.geojson')
pos_2056 = pos.to_crs(epsg=2056)
geom0 = pos_2056.geometry.iloc[0]
print(f"Pos symbol geom 0 area: {geom0.area:.4f} m^2")
radius = np.sqrt(geom0.area / np.pi)
print(f"Pos symbol radius: {radius:.4f} m")
bounds = geom0.bounds
print(f"Bounds dx: {bounds[2]-bounds[0]:.4f}, dy: {bounds[3]-bounds[1]:.4f}")

# Check Unbekannte Qualität in register
reg = gpd.read_file('sources/SRC_6d18ee871a91__register.geojson')
for c in reg.columns:
    cnt = reg[c].astype(str).str.contains('Unbekannte Qualität', case=False, na=False).sum()
    if cnt > 0:
        print(f"Col {c} has {cnt} 'Unbekannte Qualität' rows")
