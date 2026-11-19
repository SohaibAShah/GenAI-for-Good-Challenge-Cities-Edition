from rapidocr_onnxruntime import RapidOCR
from PIL import Image

im = Image.open("scripts/sheet1_bottom_insets.jpg")
crop_key = im.crop((0, 2400, 3200, 3200))
crop_key.save("scripts/tombstone_key_exact.jpg")

engine = RapidOCR()
res, _ = engine("scripts/tombstone_key_exact.jpg")
lines = sorted(res, key=lambda x: (x[0][0][1], x[0][0][0]))
print("=== EXACT SANBORN KEY TEXT ===")
for l in lines:
    print(f"  {l[0][0][1]:.0f}, {l[0][0][0]:.0f}: {l[1]}")
