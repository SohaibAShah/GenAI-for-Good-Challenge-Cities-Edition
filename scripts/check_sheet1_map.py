from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")

# Crop the map plan area of Sheet 1: x in [0, 4500], y in [1500, 7500]
crop_map1 = img1.crop((0, 1500, 4500, 7500))
crop_map1.save("scripts/sheet1_map_plan.jpg")

res, _ = engine("scripts/sheet1_map_plan.jpg")
print(f"Total detections on Sheet 1 Map Plan: {len(res) if res else 0}")
if res:
    matches = []
    for item in res:
        t = item[1]
        if any(k in t.lower() for k in ["fire", "eng", "cabin", "stage", "theatre", "hall", "block", "fremont", "fourth"]):
            matches.append((t, item[0]))
    print(f"Found {len(matches)} matching items:")
    for t, b in matches:
        print(f"  '{t}' at {b[0]}")
