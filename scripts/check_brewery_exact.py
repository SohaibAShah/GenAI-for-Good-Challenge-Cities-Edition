from PIL import Image
from rapidocr_onnxruntime import RapidOCR
import numpy as np

img2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")
crop_brewery_exact = img2.crop((4000, 4800, 4700, 5600))
crop_brewery_exact.save("scripts/brewery_exact.jpg")

engine = RapidOCR()
res, _ = engine("scripts/brewery_exact.jpg")
print("=== EXACT BREWERY OCR ===")
if res:
    for item in res:
        print(" ", item[1], "at", item[0][0])

# Check dominant non-white/black colors inside the building
arr = np.array(crop_brewery_exact)
# Reshape
pixels = arr.reshape(-1, 3)
# filter out background paper (R > 210, G > 200, B > 180) and black lines (R < 50, G < 50, B < 50)
colored = pixels[(pixels.max(axis=1) - pixels.min(axis=1) > 25) & (pixels.min(axis=1) > 40)]
if len(colored) > 0:
    mean_rgb = colored.mean(axis=0)
    print(f"\nMean color of colored pixels (R, G, B): {mean_rgb}")
    r, g, b = mean_rgb
    if r > 180 and g > 160 and b < 120:
        print("Detected material color: YELLOW (Wood / Frame construction)")
    elif r > 180 and g < 130 and b < 130:
        print("Detected material color: RED / PINK (Brick construction)")
    elif r > 140 and g > 130 and b < 100:
        print("Detected material color: OLIVE / BROWN / ADOBE (Adobe construction)")
    elif b > r and b > g:
        print("Detected material color: BLUE (Stone construction)")
    else:
        print(f"Color: R={r:.1f}, G={g:.1f}, B={b:.1f}")
