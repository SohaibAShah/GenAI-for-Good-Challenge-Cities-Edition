#!/usr/bin/env python3
import json
import rasterio
from rasterio.mask import mask
import geopandas as gpd
import numpy as np
from pathlib import Path
from pyproj import Geod

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
ct_2021_tif = PROJECT_ROOT / "sources/SRC_1c7414e9a264__cape_town_2021.tif"
eth_2021_tif = PROJECT_ROOT / "sources/SRC_a062e48f5968__ethekwini_north_2021.tif"
mun_geojson = PROJECT_ROOT / "sources/SRC_5150452c4fae__municipalities.geojson"

gdf = gpd.read_file(mun_geojson)
print("Municipalities in GeoJSON:")
print(gdf[['shapeName', 'shapeISO', 'shapeGroup', 'geometry']])

ct_geom = gdf[gdf['shapeName'].str.contains('Cape Town', case=False)]['geometry'].iloc[0]
eth_geom = gdf[gdf['shapeName'].str.contains('eThekwini', case=False)]['geometry'].iloc[0]

geod = Geod(ellps="WGS84")

# Check vector area of eThekwini covered by northern tile vs whole
eth_area_total, _ = geod.geometry_area_perimeter(eth_geom)
print(f"eThekwini total vector area: {abs(eth_area_total) / 1e6:.2f} km²")

with rasterio.open(eth_2021_tif) as src:
    eth_bounds = src.bounds
    from shapely.geometry import box
    eth_tile_box = box(*eth_bounds)
    eth_intersect = eth_geom.intersection(eth_tile_box)
    eth_intersect_area, _ = geod.geometry_area_perimeter(eth_intersect)
    pct_covered = (abs(eth_intersect_area) / abs(eth_area_total)) * 100
    print(f"eThekwini intersected vector area: {abs(eth_intersect_area) / 1e6:.2f} km²")
    print(f"Percentage covered by northern tile: {pct_covered:.2f}%")

def analyze_raster(tif_path, geom, name):
    print(f"\n==================== {name} ====================")
    with rasterio.open(tif_path) as src:
        out_image, out_transform = mask(src, [geom], crop=True, all_touched=False)
        arr = out_image[0]
        nodata = src.nodata or 0
        
        # Calculate cell areas row by row
        # Transform gives lon, lat
        rows, cols = arr.shape
        # For each row, calculate geodesic area of one cell
        row_areas = np.zeros(rows)
        for r in range(rows):
            # top left of cell
            x0, y0 = out_transform * (0, r)
            x1, y1 = out_transform * (1, r+1)
            # cell polygon: (x0, y0), (x1, y0), (x1, y1), (x0, y1)
            from shapely.geometry import box as sbox
            b = sbox(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
            a, _ = geod.geometry_area_perimeter(b)
            row_areas[r] = abs(a)
        
        # Now for valid pixels
        valid_mask = (arr != nodata) & (arr > 0)
        total_valid_cells = valid_mask.sum()
        
        # 2D array of cell areas
        area_matrix = np.repeat(row_areas[:, np.newaxis], cols, axis=1)
        valid_area_matrix = area_matrix * valid_mask
        total_valid_area_m2 = valid_area_matrix.sum()
        total_valid_area_km2 = total_valid_area_m2 / 1e6
        
        print(f"Total valid cells: {total_valid_cells}")
        print(f"Total valid area: {total_valid_area_km2:.2f} km²")
        
        # Breakdown by class
        unique_classes = np.unique(arr[valid_mask])
        class_stats = {}
        for c in unique_classes:
            c_mask = (arr == c)
            c_cells = c_mask.sum()
            c_area_m2 = (area_matrix * c_mask).sum()
            c_area_km2 = c_area_m2 / 1e6
            c_pct = (c_area_m2 / total_valid_area_m2) * 100
            class_stats[c] = {
                'cells': int(c_cells),
                'area_km2': float(c_area_km2),
                'share_pct': float(c_pct)
            }
            print(f"Class {c:3d}: cells={c_cells:8d}, area={c_area_km2:8.2f} km², share={c_pct:6.2f}%")
        
        # Tree cover is 10
        # Water is 80
        # Built up is 50
        # Non-crop vegetation: 10 (tree), 20 (shrub), 30 (grass), 90 (herb wetland), 95 (mangroves), 100 (moss/lichen)
        non_crop_classes = [10, 20, 30, 90, 95, 100]
        nc_mask = np.isin(arr, non_crop_classes)
        nc_area_km2 = (area_matrix * nc_mask).sum() / 1e6
        nc_pct = (nc_area_km2 / total_valid_area_km2) * 100
        print(f"\nNon-crop vegetation: area={nc_area_km2:.2f} km², share={nc_pct:.2f}%")
        
        # Water excluded
        land_mask = valid_mask & (arr != 80)
        land_area_km2 = (area_matrix * land_mask).sum() / 1e6
        tree_mask = (arr == 10)
        tree_area_km2 = (area_matrix * tree_mask).sum() / 1e6
        tree_pct_land = (tree_area_km2 / land_area_km2) * 100
        print(f"Tree cover (with water): {class_stats.get(10, {}).get('share_pct', 0):.2f}%")
        print(f"Tree cover (excluding water): {tree_pct_land:.2f}%")
        print(f"Difference: {tree_pct_land - class_stats.get(10, {}).get('share_pct', 0):.2f} pp")
        
        return class_stats, total_valid_area_km2

analyze_raster(ct_2021_tif, ct_geom, "Cape Town 2021")
analyze_raster(eth_2021_tif, eth_geom, "eThekwini North 2021")
