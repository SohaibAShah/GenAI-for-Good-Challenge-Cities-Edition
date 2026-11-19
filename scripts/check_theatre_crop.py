from PIL import Image
from rapidocr_onnxruntime import RapidOCR

img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")
crop = img1.crop((4800, 3400, 5800, 4400))
crop.save("scripts/tombstone_theatre.jpg", quality=95)

engine = RapidOCR()
res, _ = engine("scripts/tombstone_theatre.jpg")
print("=== THEATRE CROP OCR ===")
if res:
    for item in res:
        print(f"{item[0][0][0]:.0f}, {item[0][0][1]:.0f}: {item[1]}")
