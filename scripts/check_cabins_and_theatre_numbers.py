from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
# Let's crop wider around FEH + Cabins: y from 200 to 1000 in exact_block_l.jpg
im_block_l = Image.open("scripts/exact_block_l.jpg")
c_cabins_wide = im_block_l.crop((1100, 200, 2000, 1000))
c_cabins_wide.save("scripts/cabins_full_col.jpg")

res, _ = engine("scripts/cabins_full_col.jpg")
print("=== CABINS FULL COLUMN OCR ===")
if res:
    for r in sorted(res, key=lambda x: (x[0][0][1], x[0][0][0])):
        print(f"  y={r[0][0][1]:.0f}, x={r[0][0][0]:.0f}: '{r[1]}'")

# Also let's inspect the Stage and Theatre numbers
im_stage = Image.open("scripts/exact_stage_theatre.jpg")
# Let's crop the entire building of Stage + Theatre: x from 100 to 700, y from 150 to 800
c_building = im_stage.crop((100, 150, 700, 800))
c_building.save("scripts/building_stage_theatre.jpg")
res_b, _ = engine("scripts/building_stage_theatre.jpg")
print("\n=== BUILDING STAGE + THEATRE OCR ===")
if res_b:
    for r in sorted(res_b, key=lambda x: (x[0][0][1], x[0][0][0])):
        print(f"  y={r[0][0][1]:.0f}, x={r[0][0][0]:.0f}: '{r[1]}'")
