from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")
crop_notes_text = img1.crop((4000, 2050, 6500, 2650))
crop_notes_text.save("scripts/tombstone_notes_exact.jpg", quality=95)

res, _ = engine("scripts/tombstone_notes_exact.jpg")
print("=== EXACT NOTES TEXT ===")
lines = sorted(res, key=lambda x: (x[0][0][1], x[0][0][0]))
for l in lines:
    print(f"  {l[0][0][1]:.0f}: {l[1]}")
