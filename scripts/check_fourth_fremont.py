from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")

# Crop Fourth & Fremont area on Sheet 1: x in [500, 2500], y in [2200, 3600]
crop_fourth_fremont = img1.crop((500, 2200, 2500, 3600))
crop_fourth_fremont.save("scripts/fourth_fremont_crop.jpg")

res, _ = engine("scripts/fourth_fremont_crop.jpg")
print("=== FOURTH & FREMONT CROP OCR ===")
if res:
    for item in res:
        print(" ", item[1], "at", item[0][0])
