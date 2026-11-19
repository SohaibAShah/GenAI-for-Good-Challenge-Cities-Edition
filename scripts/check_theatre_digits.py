from PIL import Image
from rapidocr_onnxruntime import RapidOCR

im = Image.open("scripts/exact_stage_theatre.jpg")
# Let's inspect x in [100, 700], y in [400, 850]
c_tht_full = im.crop((100, 400, 650, 850))
c_tht_full.save("scripts/theatre_full_box.jpg")

engine = RapidOCR()
res, _ = engine("scripts/theatre_full_box.jpg")
print("Theatre full detections:")
if res:
    for r in sorted(res, key=lambda x: (x[0][0][1], x[0][0][0])):
        print(f"  y={r[0][0][1]:.0f}, x={r[0][0][0]:.0f}: '{r[1]}' (score={r[2]:.2f})")
