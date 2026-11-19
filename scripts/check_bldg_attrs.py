import json

with open("sources/SRC_535ab8cab643__3dbag_page_a.json") as f:
    pa = json.load(f)

with open("sources/SRC_a3f4365c0e45__3dbag_page_b.json") as f:
    pb = json.load(f)

for p in [pa, pb]:
    for f in p["features"]:
        fid = f["id"]
        co = f["CityObjects"][fid]
        attrs = co["attributes"]
        if "4561" in fid or "4563" in fid:
            print(f"\n=== {fid} ===")
            for k in sorted(attrs.keys()):
                print(f"  {k}: {attrs[k]}")
