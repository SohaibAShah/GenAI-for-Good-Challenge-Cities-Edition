import json
import numpy as np

with open("sources/SRC_535ab8cab643__3dbag_page_a.json") as f:
    pa = json.load(f)

def polygon_3d_area(poly_verts):
    # Vector area using cross product sum: 0.5 * sum(v_i x v_{i+1})
    total = np.zeros(3)
    n = len(poly_verts)
    for i in range(n):
        v1 = poly_verts[i]
        v2 = poly_verts[(i + 1) % n]
        total += np.cross(v1, v2)
    return 0.5 * np.linalg.norm(total)

def polygon_2d_topdown_area(poly_verts):
    # Top-down area in XY plane
    x = poly_verts[:, 0]
    y = poly_verts[:, 1]
    return 0.5 * np.abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1)))

def solid_volume(shell_surfaces, vertices):
    # Divergence theorem volume: sum over all faces of (1/6) * dot(v0, v1 x v2) for triangulated faces
    vol = 0.0
    for surf in shell_surfaces:
        ext_ring = surf[0]
        # fan triangulation from vertex 0
        v0 = vertices[ext_ring[0]]
        for k in range(1, len(ext_ring) - 1):
            v1 = vertices[ext_ring[k]]
            v2 = vertices[ext_ring[k + 1]]
            vol += np.dot(v0, np.cross(v1, v2)) / 6.0
    return abs(vol)

for f in pa["features"]:
    if "4563" in f["id"]:
        verts = np.array(f["vertices"])
        if f.get("transform"):
            scale = f["transform"]["scale"]
            trans = f["transform"]["translate"]
            verts = verts * scale + trans
            
        print("Feature 4563 vertices range:")
        print("  X:", verts[:, 0].min(), verts[:, 0].max())
        print("  Y:", verts[:, 1].min(), verts[:, 1].max())
        print("  Z:", verts[:, 2].min(), verts[:, 2].max())
        
        bp = f["CityObjects"][f"{f['id']}-0"]
        for g in bp["geometry"]:
            lod = g["lod"]
            shell = g["boundaries"][0] # exterior shell
            vol = solid_volume(shell, verts)
            print(f"\n--- LoD {lod} ---")
            print(f"Calculated Solid Volume: {vol:.4f} m³")
            
            # Check semantics
            sem = g.get("semantics", {})
            surfs_sem = sem.get("surfaces", [])
            vals = sem.get("values", [[]])[0]
            
            roof_area_3d = 0.0
            roof_area_2d = 0.0
            
            for s_idx, surf in enumerate(shell):
                ext_ring = surf[0]
                poly_v = verts[ext_ring]
                a3d = polygon_3d_area(poly_v)
                a2d = polygon_2d_topdown_area(poly_v)
                
                # Check holes
                for hole in surf[1:]:
                    a3d -= polygon_3d_area(verts[hole])
                    a2d -= polygon_2d_topdown_area(verts[hole])
                    
                sem_type = None
                if s_idx < len(vals) and vals[s_idx] is not None:
                    sem_type = surfs_sem[vals[s_idx]].get("type")
                    
                if sem_type == "RoofSurface":
                    roof_area_3d += a3d
                    roof_area_2d += a2d
                    
            print(f"Roof Area (3D): {roof_area_3d:.4f} m²")
            print(f"Roof Area (2D top-down): {roof_area_2d:.4f} m²")
