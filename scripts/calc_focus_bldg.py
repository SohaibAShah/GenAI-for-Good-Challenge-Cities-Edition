import json
import numpy as np

with open("sources/SRC_535ab8cab643__3dbag_page_a.json") as f:
    pa = json.load(f)

with open("sources/SRC_a3f4365c0e45__3dbag_page_b.json") as f:
    pb = json.load(f)

tr_a = pa["metadata"]["transform"]
tr_b = pb["metadata"]["transform"]

def decode_verts(raw_verts, tr):
    scale = np.array(tr["scale"])
    trans = np.array(tr["translate"])
    return np.array(raw_verts) * scale + trans

def polygon_3d_area(poly_verts):
    total = np.zeros(3)
    n = len(poly_verts)
    for i in range(n):
        v1 = poly_verts[i]
        v2 = poly_verts[(i + 1) % n]
        total += np.cross(v1, v2)
    return 0.5 * np.linalg.norm(total)

def polygon_2d_topdown_area(poly_verts):
    x = poly_verts[:, 0]
    y = poly_verts[:, 1]
    return 0.5 * np.abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1)))

def solid_volume(shell_surfaces, vertices):
    vol = 0.0
    for surf in shell_surfaces:
        ext_ring = surf[0]
        v0 = vertices[ext_ring[0]]
        for k in range(1, len(ext_ring) - 1):
            v1 = vertices[ext_ring[k]]
            v2 = vertices[ext_ring[k + 1]]
            vol += np.dot(v0, np.cross(v1, v2)) / 6.0
    return abs(vol)

# --- 1. Focus Building 0503100000004563 ---
f4563 = [f for f in pa["features"] if "4563" in f["id"]][0]
v4563 = decode_verts(f4563["vertices"], tr_a)
bp4563 = f4563["CityObjects"][f"{f4563['id']}-0"]

lod_geoms = {g["lod"]: g for g in bp4563["geometry"]}

vol_12 = solid_volume(lod_geoms["1.2"]["boundaries"][0], v4563)
vol_22 = solid_volume(lod_geoms["2.2"]["boundaries"][0], v4563)

print("=== FOCUS BUILDING 0503100000004563 ===")
print(f"Decoded LoD 1.2 Volume: {vol_12:.3f} m³")
print(f"Decoded LoD 2.2 Volume: {vol_22:.3f} m³")
vol_diff = vol_12 - vol_22
pct_red = (vol_diff / vol_12) * 100
print(f"Volume difference: {vol_diff:.3f} m³ ({pct_red:.2f}% reduction relative to LoD 1.2)")

# LoD 2.2 roof surfaces
g22 = lod_geoms["2.2"]
shell22 = g22["boundaries"][0]
sem22 = g22["semantics"]
surfs_sem = sem22["surfaces"]
vals22 = sem22["values"][0]

roof_3d = 0.0
roof_2d = 0.0

for s_idx, surf in enumerate(shell22):
    ext_v = v4563[surf[0]]
    a3 = polygon_3d_area(ext_v)
    a2 = polygon_2d_topdown_area(ext_v)
    for hole in surf[1:]:
        a3 -= polygon_3d_area(v4563[hole])
        a2 -= polygon_2d_topdown_area(v4563[hole])
        
    stype = surfs_sem[vals22[s_idx]]["type"] if vals22[s_idx] is not None else None
    if stype == "RoofSurface":
        roof_3d += a3
        roof_2d += a2

print(f"LoD 2.2 Roof 3D Area: {roof_3d:.3f} m²")
print(f"LoD 2.2 Roof 2D Top-down Area: {roof_2d:.3f} m²")
missed_pct = ((roof_3d - roof_2d) / roof_3d) * 100
print(f"Missed surface using top-down: {roof_3d - roof_2d:.3f} m² ({missed_pct:.2f}%)")

# Compare with published attributes
b_attrs = f4563["CityObjects"][f4563["id"]]["attributes"]
pub_flat = b_attrs.get("b3_opp_dak_plat", 0.0)
pub_slanted = b_attrs.get("b3_opp_dak_schuin", 0.0)
pub_sum = pub_flat + pub_slanted
print(f"Published roof attributes: flat={pub_flat}, slanted={pub_slanted}, sum={pub_sum:.2f} m²")
print(f"Difference (mesh 3D roof vs published sum): {roof_3d - pub_sum:.3f} m²")
