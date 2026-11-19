import zipfile
import json

print("=== Seremban GTFS ===")
with zipfile.ZipFile("sources/SRC_625739440a7f__seremban_a.zip") as z:
    print("seremban_a:", z.namelist())
with zipfile.ZipFile("sources/SRC_e4d02c4824ef__seremban_b.zip") as z:
    print("seremban_b:", z.namelist())

print("\n=== 3DBAG JSON ===")
with open("sources/SRC_535ab8cab643__3dbag_page_a.json") as f:
    da = json.load(f)
    print("page_a keys:", list(da.keys()))
    if "features" in da:
        print("page_a features count:", len(da["features"]))
        print("sample feature properties:", da["features"][0].get("properties", {}).keys())

with open("sources/SRC_a3f4365c0e45__3dbag_page_b.json") as f:
    db = json.load(f)
    print("page_b keys:", list(db.keys()))
    if "features" in db:
        print("page_b features count:", len(db["features"]))
