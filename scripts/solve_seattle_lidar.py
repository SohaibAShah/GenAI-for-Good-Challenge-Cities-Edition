import laspy
import rasterio
import xml.etree.ElementTree as ET
import numpy as np

laz_path = "sources/SRC_43a81f2c544c__Survey.laz"
guide_path = "sources/SRC_736da2a3bcf3__ReadingGuide.md"
xml_path = "sources/SRC_ba4d4f7707e8__SurveyMetadata.xml"
report_path = "sources/SRC_f7c1c25978c4__LidarQualityReport.txt"
c2_path = "sources/SRC_eef2ede17e57__class2_min_elevation_ftUS.tif"
elig_path = "sources/SRC_ab27302fdbf5__eligible_max_elevation_ftUS.tif"

print("--- ReadingGuide.md ---")
with open(guide_path, "r") as f:
    print(f.read())

print("\n--- SurveyMetadata.xml (dates & coords) ---")
tree = ET.parse(xml_path)
root = tree.getroot()
# Search for dates
for elem in root.iter():
    if "date" in elem.tag.lower() or "time" in elem.tag.lower() or "bounding" in elem.tag.lower() or "horiz" in elem.tag.lower() or "vert" in elem.tag.lower():
        text = (elem.text or "").strip()
        if text:
            print(f"{elem.tag}: {text}")

print("\n--- Inspecting Survey.laz ---")
las = laspy.read(laz_path)
print(f"Total points: {len(las.points)}")
print("Header scales:", las.header.scales)
print("Header offsets:", las.header.offsets)
print("Header min:", las.header.mins)
print("Header max:", las.header.maxs)

# Point dimensions
print("Point format dimensions:", list(las.point_format.dimension_names))

# Classification counts
classes, counts = np.unique(las.classification, return_counts=True)
for c, cnt in zip(classes, counts):
    print(f"Class {c}: {cnt}")

# Returns
returns, ret_counts = np.unique(las.return_number, return_counts=True)
for r, cnt in zip(returns, ret_counts):
    print(f"Return {r}: {cnt}")

num_returns, nr_counts = np.unique(las.number_of_returns, return_counts=True)
for nr, cnt in zip(num_returns, nr_counts):
    print(f"Num returns {nr}: {cnt}")

# Withheld flag
# In laspy: las.withheld or las.synthetic
if hasattr(las, "withheld"):
    print("Withheld count:", np.sum(las.withheld))

# Noise classes: 7 (low noise) and 18 (high noise)
c7_count = np.sum(las.classification == 7)
c18_count = np.sum(las.classification == 18)
withheld_mask = las.withheld if hasattr(las, "withheld") else np.zeros(len(las), dtype=bool)
noise_or_withheld = withheld_mask | (las.classification == 7) | (las.classification == 18)
print(f"Class 7: {c7_count}, Class 18: {c18_count}, Withheld: {np.sum(withheld_mask)}")
print(f"Total noise_or_withheld removed: {np.sum(noise_or_withheld)}, Remaining: {len(las) - np.sum(noise_or_withheld)}")

# Bare earth (class 2)
c2_mask = las.classification == 2
c2_z = las.z[c2_mask] * las.header.scales[2] + las.header.offsets[2]
ft_to_m = 1200.0 / 3937.0
print(f"Class 2 count: {len(c2_z)}")
print(f"Class 2 min Z (ft): {c2_z.min():.2f}, in m: {c2_z.min() * ft_to_m:.2f}")
print(f"Class 2 max Z (ft): {c2_z.max():.2f}, in m: {c2_z.max() * ft_to_m:.2f}")

# Min elevation overall:
all_z = las.z * las.header.scales[2] + las.header.offsets[2]
min_idx = np.argmin(all_z)
print(f"Overall min Z: {all_z[min_idx]:.2f} ft in class {las.classification[min_idx]}")

# First returns:
first_ret_mask = las.return_number == 1
print(f"First returns count: {np.sum(first_ret_mask)} ({np.sum(first_ret_mask)/len(las)*100:.2f}%)")

# First and last returns:
# Last return is return_number == number_of_returns
last_ret_mask = las.return_number == las.number_of_returns
both_mask = first_ret_mask & last_ret_mask # single returns
first_or_last = first_ret_mask | last_ret_mask
print(f"Last returns count: {np.sum(last_ret_mask)}")
print(f"Both first and last (single return): {np.sum(both_mask)}")
print(f"First or last (survive without duplication): {np.sum(first_or_last)}")

# Area and density:
x_extent = (las.header.maxs[0] - las.header.mins[0]) * ft_to_m
y_extent = (las.header.maxs[1] - las.header.mins[1]) * ft_to_m
rect_area_m2 = x_extent * y_extent
density = len(las) / rect_area_m2
print(f"Rectangle x: {x_extent:.2f} m, y: {y_extent:.2f} m, Area: {rect_area_m2:.2f} m2, Density: {density:.2f} pts/m2")

# Highest Z:
max_z = all_z.max()
print(f"Max Z: {max_z:.2f} ft, in m: {max_z * ft_to_m:.2f} m")

print("\n--- Inspecting teaching rasters ---")
with rasterio.open(c2_path) as src_c2, rasterio.open(elig_path) as src_elig:
    r_c2 = src_c2.read(1)
    r_elig = src_elig.read(1)
    nodata_c2 = src_c2.nodata
    nodata_elig = src_elig.nodata
    print("c2 shape:", r_c2.shape, "transform:", src_c2.transform, "nodata:", nodata_c2)
    print("elig shape:", r_elig.shape, "transform:", src_elig.transform, "nodata:", nodata_elig)
    
    # Valid masks
    valid_c2 = (r_c2 != nodata_c2) & ~np.isnan(r_c2)
    valid_elig = (r_elig != nodata_elig) & ~np.isnan(r_elig)
    
    # Cells with max-return grid value but no class-2 grid value:
    elig_only = valid_elig & ~valid_c2
    # Area per cell:
    # Transform has pixel size in survey feet:
    px_ft = abs(src_c2.transform[0])
    py_ft = abs(src_c2.transform[4])
    cell_area_m2 = (px_ft * ft_to_m) * (py_ft * ft_to_m)
    print(f"Cell size: {px_ft} x {py_ft} ft. Cell area in m2: {cell_area_m2:.4f} m2")
    
    elig_only_area_m2 = np.sum(elig_only) * cell_area_m2
    elig_only_ha = elig_only_area_m2 / 10000.0
    print(f"Cells with elig but no c2: {np.sum(elig_only)}. Area: {elig_only_ha:.2f} ha ({elig_only_ha:.4f} ha)")
    
    # Both values present:
    both_valid = valid_c2 & valid_elig
    print(f"Cells with both teaching-grid values: {np.sum(both_valid)}")
    diff = r_elig[both_valid] - r_c2[both_valid]
    diff_ge_30 = np.sum(diff >= 30.0)
    print(f"Cells where diff >= 30 ft: {diff_ge_30}")
