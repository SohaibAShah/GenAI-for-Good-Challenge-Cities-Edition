from rapidocr_onnxruntime import RapidOCR
from PIL import Image

im = Image.open("scripts/sheet1_bottom_insets.jpg")
crop_symbols = im.crop((0, 2000, 1500, 2500))
crop_symbols.save("scripts/tombstone_symbols_key.jpg")

engine = RapidOCR()
res, _ = engine("scripts/tombstone_symbols_key.jpg")
lines = sorted(res, key=lambda x: (x[0][0][1], x[0][0][0]))
print("=== EXACT SYMBOLS KEY ===")
for l in lines:
    print(f"  {l[0][0][1]:.0f}, {l[0][0][0]:.0f}: {l[1]}")
