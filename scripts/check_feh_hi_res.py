from PIL import Image
from rapidocr_onnxruntime import RapidOCR

im2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")
# Crop FEH with high resolution: x in [3800, 4050], y in [6980, 7180]
c_feh = im2.crop((3800, 6980, 4050, 7180))
c_feh.save("scripts/feh_hi_res.jpg")

engine = RapidOCR()
res, _ = engine("scripts/feh_hi_res.jpg")
print("=== FEH HI RES OCR ===")
if res:
    for r in sorted(res, key=lambda x: (x[0][0][1], x[0][0][0])):
        print(f"  y={r[0][0][1]:.0f}, x={r[0][0][0]:.0f}: '{r[1]}' (score={r[2]:.2f})")
