from PIL import Image
import numpy as np
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
im_block_l = Image.open("scripts/exact_block_l.jpg")
im_stage = Image.open("scripts/exact_stage_theatre.jpg")

# Crop Fire Eng Ho specifically: in cabins_full_col, it was at y in [200, 350], x in [500, 650]
# In exact_block_l, cabins_full_col starts at x=1100, y=200
# So Fire Eng Ho is at x in [1600, 1780], y in [400, 560]
c_feh = im_block_l.crop((1600, 380, 1800, 560))
c_feh.save("scripts/feh_exact_box.jpg")
res_feh, _ = engine("scripts/feh_exact_box.jpg")
print("=== FEH EXACT BOX OCR ===")
if res_feh:
    for r in res_feh:
        print(f"  {r[0][0][1]:.0f}, {r[0][0][0]:.0f}: '{r[1]}'")

# Check color of FEH:
arr_feh = np.array(c_feh)
# filter non-paper pixels
pixels = arr_feh.reshape(-1, 3)
colored = pixels[(pixels.max(axis=1) - pixels.min(axis=1) > 20) & (pixels.min(axis=1) > 30)]
if len(colored) > 0:
    mean_rgb = colored.mean(axis=0)
    print("FEH colored pixels mean (R, G, B):", mean_rgb)

# Check Theatre full height to see what numbers are in it
# in building_stage_theatre: Stage was at y in [100, 300], Theatre was below it at y in [300, 750]
c_theatre_all = im_stage.crop((100, 300, 600, 750))
c_theatre_all.save("scripts/theatre_full.jpg")
res_tht, _ = engine("scripts/theatre_full.jpg")
print("\n=== THEATRE FULL OCR ===")
if res_tht:
    for r in sorted(res_tht, key=lambda x: (x[0][0][1], x[0][0][0])):
        print(f"  {r[0][0][1]:.0f}, {r[0][0][0]:.0f}: '{r[1]}'")
