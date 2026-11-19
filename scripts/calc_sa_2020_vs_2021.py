#!/usr/bin/env python3
import rasterio
from rasterio.mask import mask
import geopandas as gpd
import numpy as np
from pathlib import Path
from pyproj import Geod

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
tif_2020 = PROJECT_ROOT / "sources/SRC_64eab3416b2b__cape_town_2020.tif"
tif_2021 = PROJECT_ROOT / "sources/SRC_1c7414e9a264__cape_town_2021.tif"
mun_geojson = PROJECT_ROOT / "sources/SRC_5150452c4fae__municipalities.geojson"

gdf = gpd.read_file(mun_geojson)
ct_geom = gdf[gdf['shapeName'].str.contains('Cape Town', case=False)]['geometry'].iloc[0]

geod = Geod(ellps="WGS84")

with rasterio.open(tif_2020) as src20, rasterio.open(tif_2021) as src21:
    print("2020 transform:", src20.transform, "crs:", src20.crs, "shape:", src20.shape)
    print("2021 transform:", src21.transform, "crs:", src21.crs, "shape:", src21.shape)
    same_grid = (src20.transform == src21.transform) and (src20.shape == src21.shape)
    print(f"Exactly same grid? {same_grid}")

    img20, _ = mask(src20, [ct_geom], crop=True, all_touched=False)
    img21, transform = mask(src21, [ct_geom], crop=True, all_touched=False)
    
    a20 = img20[0]
    a21 = img21[0]
    
    # Calculate row geodesic cell areas
    rows, cols = a20.shape
    row_areas = np.zeros(rows)
    for r in range(rows):
        x0, y0 = transform * (0, r)
        x1, y1 = transform * (1, r+1)
        from shapely.geometry import box as sbox
        b = sbox(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
        a, _ = geod.geometry_area_perimeter(b)
        row_areas[r] = abs(a)
    area_matrix = np.repeat(row_areas[:, np.newaxis], cols, axis=1)
    
    # Jointly valid mask
    valid_joint = (a20 > 0) & (a21 > 0)
    print(f"Jointly valid cells: {valid_joint.sum()}")
    
    # Tree cover is 10
    tc20_mask = (a20 == 10) & valid_joint
    tc21_mask = (a21 == 10) & valid_joint
    
    tc20_cells = tc20_mask.sum()
    tc21_cells = tc21_mask.sum()
    tc20_area_km2 = (area_matrix * tc20_mask).sum() / 1e6
    tc21_area_km2 = (area_matrix * tc21_mask).sum() / 1e6
    diff_area_km2 = tc21_area_km2 - tc20_area_km2
    pct_increase = (diff_area_km2 / tc20_area_km2) * 100
    
    print(f"\n2020 Tree cover: cells={tc20_cells}, area={tc20_area_km2:.2f} km²")
    print(f"2021 Tree cover: cells={tc21_cells}, area={tc21_area_km2:.2f} km²")
    print(f"Difference: {diff_area_km2:+.2f} km², pct: {pct_increase:+.2f}%")
    
    # Share of jointly valid cells with a different label
    diff_label_mask = (a20 != a21) & valid_joint
    diff_label_cells = diff_label_mask.sum()
    diff_label_pct = (diff_label_cells / valid_joint.sum()) * 100
    print(f"\nCells with different label: {diff_label_cells} / {valid_joint.sum()} ({diff_label_pct:.2f}%)")
    
    # Cells moving from Tree cover (10) to Built-up (50)
    tc_to_bu_mask = (a20 == 10) & (a21 == 50) & valid_joint
    tc_to_bu_cells = tc_to_bu_mask.sum()
    tc_to_bu_area_km2 = (area_matrix * tc_to_bu_mask).sum() / 1e6
    print(f"\nTree cover to Built-up: cells={tc_to_bu_cells}, area={tc_to_bu_area_km2:.2f} km²")
    
    # Newly tree-labelled vs stopped being tree-labelled
    new_tree_mask = (a20 != 10) & (a21 == 10) & valid_joint
    lost_tree_mask = (a20 == 10) & (a21 != 10) & valid_joint
    new_tree_cells = new_tree_mask.sum()
    lost_tree_cells = lost_tree_mask.sum()
    net_cell_change = tc21_cells - tc20_cells
    balance = new_tree_cells - lost_tree_cells
    print(f"\nNewly tree-labelled: {new_tree_cells}")
    print(f"Stopped being tree-labelled: {lost_tree_cells}")
    print(f"Balance (new - lost): {balance}")
    print(f"Net change (2021 - 2020): {net_cell_change}")
    print(f"Matches? {balance == net_cell_change}")
