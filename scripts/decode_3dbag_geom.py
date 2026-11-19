import json
import numpy as np

with open("sources/SRC_535ab8cab643__3dbag_page_a.json") as f:
    pa = json.load(f)

# CityJSON Feature has vertices transform
# In CityJSON, vertices may be scaled/translated if "transform" is in root metadata or feature
transform_a = pa.get("transform")
metadata_a = pa.get("metadata", {})
print("Page A transform:", transform_a)

def get_decoded_vertices(feature, root_obj):
    verts = feature.get("vertices", [])
    tr = feature.get("transform") or root_obj.get("transform")
    if tr:
        scale = tr.get("scale", [1, 1, 1])
        trans = tr.get("translate", [0, 0, 0])
        decoded = []
        for v in verts:
            decoded.append([
                v[0] * scale[0] + trans[0],
                v[1] * scale[1] + trans[1],
                v[2] * scale[2] + trans[2]
            ])
        return np.array(decoded)
    return np.array(verts)

# Let's inspect feature 0503100000004563
for f in pa["features"]:
    if "4563" in f["id"]:
        verts = get_decoded_vertices(f, pa)
        print(f"\nFeature {f['id']}: vertices count = {len(verts)}")
        bp = f["CityObjects"][f"{f['id']}-0"]
        for g in bp["geometry"]:
            print(f"Geometry type: {g['type']}, lod: {g['lod']}")
            print("  boundaries shape/levels:", type(g["boundaries"]), len(g["boundaries"]))
            if "semantics" in g:
                print("  semantics keys:", g["semantics"].keys())
