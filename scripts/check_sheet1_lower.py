from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")

# Search the lower half of sheet 1
crop_lower = img1.crop((0, 3500, 4500, 7700))
crop_lower.save("scripts/sheet1_lower.jpg")

res, _ = engine("scripts/sheet1_lower.jpg")
print("=== SHEET 1 LOWER HALF OCR ===")
if res:
    matches = [item[1] for item in res if any(k in item[1].lower() for k in ["cabin", "miner", "eng", "fire", "block", "ho."])]
    print(f"Found {len(matches)} matches:")
    for m in matches:
        print(" ", m)
