from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
im1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")

# Sheet 1 has a main map (Sixth to Seventh) and several small insets
# Insets are usually enclosed in neat black border boxes
# Let's check the bottom half of Sheet 1: y in [4000, 7707]
# Left side: x in [0, 3000]
crop_insets = im1.crop((0, 4000, 3200, 7707))
crop_insets.save("scripts/sheet1_bottom_insets.jpg", quality=90)

res, _ = engine("scripts/sheet1_bottom_insets.jpg")
lines = sorted(res, key=lambda x: (x[0][0][1], x[0][0][0]))
for l in lines:
    t = l[1]
    low = t.lower()
    if any(k in low for k in ["block", "gas", "cabin", "miner", "eng", "fire", "works", "l", "ho", "stage", "theat"]):
        print(f"  {l[0][0][1]:.0f}, {l[0][0][0]:.0f}: {t}")
