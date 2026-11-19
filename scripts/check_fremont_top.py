from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")

crop = img1.crop((800, 400, 2600, 1800))
crop.save("scripts/fremont_top_crop.jpg")

res, _ = engine("scripts/fremont_top_crop.jpg")
print("=== FREMONT TOP CROP ===")
if res:
    for item in res:
        print(" ", item[1], "at", item[0][0])
