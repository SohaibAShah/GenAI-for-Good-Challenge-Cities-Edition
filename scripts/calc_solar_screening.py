import json
import numpy as np

with open("sources/SRC_535ab8cab643__3dbag_page_a.json") as f:
    pa = json.load(f)

with open("sources/SRC_a3f4365c0e45__3dbag_page_b.json") as f:
    pb = json.load(f)

def polygon_3d_area(poly_verts):
    total = np.zeros(3)
    n = len(poly_verts)
    for i in range(n):
        v1 = poly_verts[i]
        v2 = poly_verts[(i + 1) % n]
        total += np.cross(v1, v2)
    return 0.5 * np.linalg.norm(total)

# Distinct features across A and B
seen_ids = set()
distinct_features = []

for p, tr in [(pa, pa["metadata"]["transform"]), (pb, pb["metadata"]["transform"])]:
    for f in p["features"]:
        fid = f["id"]
        if fid not in seen_ids:
            seen_ids.add(fid)
            distinct_features.append((f, tr))

print(f"Total distinct buildings: {len(distinct_features)}")

total_screened_area = 0.0

for f, tr in distinct_features:
    fid = f["id"]
    scale = np.array(tr["scale"])
    trans = np.array(tr["translate"])
    verts = np.array(f["vertices"]) * scale + trans
    
    bp = f["CityObjects"][f"{fid}-0"]
    geoms = {g["lod"]: g for g in bp["geometry"]}
    g22 = geoms["2.2"]
    
    shell = g22["boundaries"][0]
    sem = g22["semantics"]
    surfs_sem = sem["surfaces"]
    vals = sem["values"][0]
    
    print(f"\nBuilding {fid}:")
    for s_idx, surf in enumerate(shell):
        sem_val = vals[s_idx]
        if sem_val is not None:
            s_dict = surfs_sem[sem_val]
            stype = s_dict.get("type")
            if stype == "RoofSurface":
                # Check azimuth and tilt
                tilt = s_dict.get("b3_hellingshoek")
                azimuth = s_dict.get("b3_azimut")
                
                # compute 3D area
                a3 = polygon_3d_area(verts[surf[0]])
                for h in surf[1:]:
                    a3 -= polygon_3d_area(verts[h])
                    
                passes = False
                if tilt is not None and azimuth is not None:
                    if 15.0 <= tilt <= 50.0 and 90.0 <= azimuth <= 180.0:
                        passes = True
                        total_screened_area += a3
                        
                print(f"  Roof face {s_idx}: tilt={tilt}, az={azimuth}, area={a3:.3f} m², passes={passes}")

print("\n================ SOLAR SUMMARY ================")
print(f"Total Qualifying Roof Area: {total_screened_area:.4f} m² (rounded: {total_screened_area:.2f} m²)")
panel_area = total_screened_area * 0.55
kwp = (panel_area * 200.0) / 1000.0 # 200 Wp / m² -> / 1000 = kWp
print(f"Panel Area (55%): {panel_area:.4f} m²")
print(f"Peak Panel Capacity: {kwp:.4f} kWp (rounded: {kwp:.2f} kWp)")
