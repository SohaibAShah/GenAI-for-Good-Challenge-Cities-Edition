from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")

crop = img1.crop((0, 1600, 2500, 2700))
crop.save("scripts/fremont_detail_upper.jpg")

res, _ = engine("scripts/fremont_detail_upper.jpg")
print("=== FREMONT UPPER DETAIL ===")
if res:
    for item in res:
        print(" ", item[1], "at", item[0][0])
