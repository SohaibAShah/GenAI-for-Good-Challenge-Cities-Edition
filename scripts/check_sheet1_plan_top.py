from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")

# Let's crop the street plan area on sheet 1: x in [0, 4000], y in [0, 4000]
crop_plan = img1.crop((0, 0, 4000, 3500))
crop_plan.save("scripts/sheet1_plan_top.jpg")

res, _ = engine("scripts/sheet1_plan_top.jpg")
print(f"Detections in top plan: {len(res) if res else 0}")
if res:
    for item in res:
        t = item[1]
        b = item[0]
        if any(k in t.lower() for k in ["hall", "theat", "stage", "eng", "fire", "cabin", "block", "fremont", "fourth"]):
            print(f"  '{t}' at {b[0]}")
