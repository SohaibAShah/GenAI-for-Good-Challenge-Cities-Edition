from PIL import Image
from rapidocr_onnxruntime import RapidOCR
import numpy as np

im2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")
engine = RapidOCR()

# 1. Stage & Theatre Crop
crop_stage = im2.crop((800, 1600, 1600, 2600))
crop_stage.save("scripts/exact_stage_theatre.jpg", quality=95)

res_stage, _ = engine("scripts/exact_stage_theatre.jpg")
print("=== STAGE & THEATRE OCR ===")
lines_stage = sorted(res_stage, key=lambda x: (x[0][0][1], x[0][0][0]))
for l in lines_stage:
    print(f"  {l[0][0][1]:.0f}, {l[0][0][0]:.0f}: {l[1]}")

# 2. Block L / Fire Eng Ho & Miners Cabins Crop
crop_block_l = im2.crop((2200, 6600, 4300, 7500))
crop_block_l.save("scripts/exact_block_l.jpg", quality=95)

res_block_l, _ = engine("scripts/exact_block_l.jpg")
print("\n=== BLOCK L / FIRE ENG HO & MINERS CABINS OCR ===")
lines_block_l = sorted(res_block_l, key=lambda x: (x[0][0][1], x[0][0][0]))
for l in lines_block_l:
    print(f"  {l[0][0][1]:.0f}, {l[0][0][0]:.0f}: {l[1]}")
