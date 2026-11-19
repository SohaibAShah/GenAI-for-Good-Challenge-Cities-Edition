from PIL import Image
from rapidocr_onnxruntime import RapidOCR

img2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")
crop_brew_streets = img2.crop((3500, 4200, 5500, 6200))
crop_brew_streets.save("scripts/brewery_streets.jpg", quality=95)

engine = RapidOCR()
res, _ = engine("scripts/brewery_streets.jpg")
print("=== BREWERY SURROUNDING STREETS & LABELS ===")
lines = sorted(res, key=lambda x: (x[0][0][1], x[0][0][0]))
for l in lines:
    t = l[1]
    low = t.lower()
    if any(k in low for k in ["brew", "allen", "fremont", "fifth", "sixth", "5th", "6th", "st", "adobe", "brick", "frame"]):
        print(f"  {l[0][0][1]:.0f}, {l[0][0][0]:.0f}: {t}")
