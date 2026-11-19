import laspy
import rasterio
import xml.etree.ElementTree as ET
import numpy as np

laz_path = "sources/SRC_43a81f2c544c__Survey.laz"
xml_path = "sources/SRC_ba4d4f7707e8__SurveyMetadata.xml"
las = laspy.read(laz_path)

ft_to_m = 1200.0 / 3937.0

# Scaled Z: las.z is integer, las.z * scale + offset
# In laspy 2.x, las.z is the scaled coordinate! (las.Z is the unscaled integer)
print("las.z min:", np.min(las.z), "max:", np.max(las.z))
print("las.Z min:", np.min(las.Z), "max:", np.max(las.Z))

z_arr = np.array(las.z)
class_arr = np.array(las.classification)

# Check class 2 elevations:
c2_mask = class_arr == 2
c2_z = z_arr[c2_mask]
print(f"Class 2 count: {len(c2_z)}")
print(f"Class 2 min Z (ft): {c2_z.min():.2f}, in m: {c2_z.min() * ft_to_m:.2f}")
print(f"Class 2 max Z (ft): {c2_z.max():.2f}, in m: {c2_z.max() * ft_to_m:.2f}")

# Min elevation overall:
min_idx = np.argmin(z_arr)
print(f"Overall min Z: {z_arr[min_idx]:.2f} ft in class {class_arr[min_idx]}")

# Max elevation overall:
max_idx = np.argmax(z_arr)
print(f"Overall max Z: {z_arr[max_idx]:.2f} ft in class {class_arr[max_idx]}, in m: {z_arr[max_idx] * ft_to_m:.2f} m")

# Let's check withheld and noise classes overlap:
withheld = np.array(las.withheld)
c7 = class_arr == 7
c18 = class_arr == 18
print("Withheld count:", np.sum(withheld))
print("Class 7 count:", np.sum(c7))
print("Class 18 count:", np.sum(c18))
print("Withheld AND (c7 or c18):", np.sum(withheld & (c7 | c18)))
print("Withheld OR c7 OR c18:", np.sum(withheld | c7 | c18))
print("Sum of withheld + c7 + c18:", np.sum(withheld) + np.sum(c7) + np.sum(c18))
print("Total points:", len(las))
print("Remaining points:", len(las) - np.sum(withheld | c7 | c18))

# Let's inspect XML for CRS:
tree = ET.parse(xml_path)
root = tree.getroot()
for elem in root.iter():
    if any(k in elem.tag.lower() for k in ["horiz", "vert", "proj", "datum", "grid", "coord", "units", "spcs"]):
        print(f"<{elem.tag}>: {(elem.text or '').strip()}")
