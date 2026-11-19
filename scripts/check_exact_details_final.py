from PIL import Image
from rapidocr_onnxruntime import RapidOCR

im_cabins = Image.open("scripts/cabins_full_col.jpg")
im_bldg = Image.open("scripts/building_stage_theatre.jpg")
engine = RapidOCR()

# Check below B in cabins
c_below_b = im_cabins.crop((300, 450, 700, 850))
c_below_b.save("scripts/cabins_below_b.jpg")
res_below_b, _ = engine("scripts/cabins_below_b.jpg")
print("=== CABINS BELOW B OCR ===")
if res_below_b:
    for r in sorted(res_below_b, key=lambda x: (x[0][0][1], x[0][0][0])):
        print(f"  y={r[0][0][1]:.0f}, x={r[0][0][0]:.0f}: '{r[1]}'")

# Check Theatre interior details
c_theatre_int = im_bldg.crop((150, 250, 600, 650))
c_theatre_int.save("scripts/theatre_interior.jpg")
res_tht, _ = engine("scripts/theatre_interior.jpg")
print("\n=== THEATRE INTERIOR OCR ===")
if res_tht:
    for r in sorted(res_tht, key=lambda x: (x[0][0][1], x[0][0][0])):
        print(f"  y={r[0][0][1]:.0f}, x={r[0][0][0]:.0f}: '{r[1]}'")
