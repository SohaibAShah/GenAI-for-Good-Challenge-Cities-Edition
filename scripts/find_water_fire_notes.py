from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")

# The title block, notes, and index are typically on the right or top/bottom of sheet 1
# Let's crop x from 4000 to 6500, y from 0 to 4000
crop_notes = img1.crop((4000, 0, 6510, 4000))
crop_notes.save("scripts/sheet1_notes_area.jpg", quality=95)

res, _ = engine("scripts/sheet1_notes_area.jpg")
print("=== NOTES OCR ===")
if res:
    for item in res:
        text = item[1]
        if any(w in text.lower() for w in ["water", "fire", "hose", "cart", "engine", "huachuca", "pipe", "hydrant", "department", "pressure", "gallon", "tank"]):
            print(f"  {item[0][0][1]:.0f}, {item[0][0][0]:.0f}: {text}")
