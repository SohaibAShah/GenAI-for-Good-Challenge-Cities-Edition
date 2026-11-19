from PIL import Image
from rapidocr_onnxruntime import RapidOCR
import numpy as np

im_stage = Image.open("scripts/exact_stage_theatre.jpg")
im_block_l = Image.open("scripts/exact_block_l.jpg")
engine = RapidOCR()

# 1. Theatre wider crop: x from 0 to 800, y from 400 to 1000
crop_tht_wide = im_stage.crop((0, 400, 800, 1000))
crop_tht_wide.save("scripts/theatre_wide.jpg")
res_tht, _ = engine("scripts/theatre_wide.jpg")
print("=== THEATRE WIDE OCR ===")
if res_tht:
    for r in sorted(res_tht, key=lambda x: (x[0][0][1], x[0][0][0])):
        print(f"  {r[0][0][1]:.0f}, {r[0][0][0]:.0f}: {r[1]}")

# 2. Block L: let's crop the entire Fire Eng Ho + Cabins region: x from 1200 to 2000, y from 300 to 900
crop_feh_all = im_block_l.crop((1200, 300, 2000, 900))
crop_feh_all.save("scripts/feh_cabins_all.jpg")
res_feh, _ = engine("scripts/feh_cabins_all.jpg")
print("\n=== FEH + CABINS ALL OCR ===")
if res_feh:
    for r in sorted(res_feh, key=lambda x: (x[0][0][1], x[0][0][0])):
        print(f"  {r[0][0][1]:.0f}, {r[0][0][0]:.0f}: {r[1]}")

# Also check colors and pixel values inside Fire Eng Ho and Cabins
arr_feh = np.array(crop_feh_all)
print("Crop shape:", arr_feh.shape)
