import json

with open("sources/SRC_535ab8cab643__3dbag_page_a.json") as f:
    pa = json.load(f)

with open("sources/SRC_a3f4365c0e45__3dbag_page_b.json") as f:
    pb = json.load(f)

print("Page A keys:", pa.keys())
print("Page A numberMatched:", pa.get("numberMatched"), "numberReturned:", pa.get("numberReturned"))
print("Page B numberMatched:", pb.get("numberMatched"), "numberReturned:", pb.get("numberReturned"))

# Distinct building IDs
feats_a = pa.get("features", [])
feats_b = pb.get("features", [])

print(f"Features in A: {len(feats_a)}, Features in B: {len(feats_b)}")

for i, f in enumerate(feats_a + feats_b):
    cid = f.get("id")
    props = f.get("properties", {})
    ident = props.get("identificatie")
    bldg_id = props.get("b3_bag_bag_id") or ident
    print(f"\nFeature {i+1}: ID={cid}, ident={ident}, bldg_id={bldg_id}")
    print("  Properties keys:", list(props.keys())[:15])
    print("  Construction year:", props.get("oorspronkelijk_bouwjaar"), "b3_status:", props.get("b3_status"))
    print("  Heights:", {k: props[k] for k in props if "dak" in k or "hoogte" in k or "ridge" in k})
    print("  Roof areas:", {k: props[k] for k in props if "oppervlak" in k or "area" in k or "dak" in k})
    print("  CityObjects:", list(f.get("CityObjects", {}).keys()) if "CityObjects" in f else "No CityObjects")
