import json

with open("sources/SRC_535ab8cab643__3dbag_page_a.json") as f:
    pa = json.load(f)

with open("sources/SRC_a3f4365c0e45__3dbag_page_b.json") as f:
    pb = json.load(f)

for page_name, p in [("Page A", pa), ("Page B", pb)]:
    print(f"\n================ {page_name} ================")
    print("links:", [l.get("rel") for l in p.get("links", [])])
    for f in p["features"]:
        fid = f["id"]
        cos = f.get("CityObjects", {})
        print(f"\nFeature {fid}:")
        for co_id, co in cos.items():
            print(f"  CityObject: {co_id} (type: {co.get('type')})")
            attrs = co.get("attributes", {})
            print("    Attributes keys:", list(attrs.keys()))
            for k in ["oorspronkelijk_bouwjaar", "b3_bouwlagen", "b3_dak_type", "b3_h_dak_50p", "b3_h_dak_70p", "b3_h_maaiveld", "b3_volume_lod12", "b3_volume_lod22", "b3_opp_grond", "b3_opp_dak_plat", "b3_opp_dak_schuin"]:
                if k in attrs:
                    print(f"      {k}: {attrs[k]}")
            geoms = co.get("geometry", [])
            print(f"    Geometries: {len(geoms)}")
            for g in geoms:
                print(f"      lod: {g.get('lod')}, type: {g.get('type')}")
