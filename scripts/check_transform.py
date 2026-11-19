import json

with open("sources/SRC_535ab8cab643__3dbag_page_a.json") as f:
    pa = json.load(f)

for k, v in pa.items():
    if k != "features":
        print(k, ":", type(v), v if not isinstance(v, (list, dict)) else list(v)[:5])

if "metadata" in pa:
    print("Metadata:", pa["metadata"])
