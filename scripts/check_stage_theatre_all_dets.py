from PIL import Image
from rapidocr_onnxruntime import RapidOCR

im_stage = Image.open("scripts/exact_stage_theatre.jpg")
engine = RapidOCR()
# Let's crop the entire corner near Fourth and Fremont
# On sheet 2: x around 800 to 1600, y around 1600 to 2600
res, _ = engine(im_stage)
print("=== EXACT STAGE THEATRE ALL DETECTIONS ===")
for r in sorted(res, key=lambda x: (x[0][0][1], x[0][0][0])):
    print(f"y={r[0][0][1]:.0f}, x={r[0][0][0]:.0f}: '{r[1]}' (score={r[2]:.2f})")
