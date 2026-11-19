from PIL import Image
from rapidocr_onnxruntime import RapidOCR
import numpy as np

im_stage = Image.open("scripts/exact_stage_theatre.jpg")
im_block_l = Image.open("scripts/exact_block_l.jpg")
engine = RapidOCR()

# In Stage & Theatre: let's crop Stage and Theatre separately
# Stage: y in [200, 500], x in [200, 600]
crop_stg = im_stage.crop((150, 150, 650, 550))
crop_stg.save("scripts/stage_part.jpg")
res_stg, _ = engine("scripts/stage_part.jpg")
print("=== STAGE PART OCR ===")
if res_stg:
    for r in res_stg:
        print(f"  {r[0][0][1]:.0f}, {r[0][0][0]:.0f}: {r[1]}")

# Theatre: y in [450, 850], x in [200, 700]
crop_tht = im_stage.crop((150, 450, 700, 850))
crop_tht.save("scripts/theatre_part.jpg")
res_tht, _ = engine("scripts/theatre_part.jpg")
print("\n=== THEATRE PART OCR ===")
if res_tht:
    for r in res_tht:
        print(f"  {r[0][0][1]:.0f}, {r[0][0][0]:.0f}: {r[1]}")

# Fire Eng Ho: x in [1400, 1800], y in [350, 650]
crop_feh = im_block_l.crop((1400, 350, 1850, 650))
crop_feh.save("scripts/fire_eng_ho.jpg")
res_feh, _ = engine("scripts/fire_eng_ho.jpg")
print("\n=== FIRE ENG HO OCR ===")
if res_feh:
    for r in res_feh:
        print(f"  {r[0][0][1]:.0f}, {r[0][0][0]:.0f}: {r[1]}")

# Miners Cabins beside Fire Eng Ho: x in [1300, 1800], y in [450, 850]
crop_cabins = im_block_l.crop((1300, 450, 1800, 850))
crop_cabins.save("scripts/cabins_beside_feh.jpg")
res_cabins, _ = engine("scripts/cabins_beside_feh.jpg")
print("\n=== CABINS BESIDE FEH OCR ===")
if res_cabins:
    for r in res_cabins:
        print(f"  {r[0][0][1]:.0f}, {r[0][0][0]:.0f}: {r[1]}")
