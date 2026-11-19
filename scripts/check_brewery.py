from PIL import Image
from rapidocr_onnxruntime import RapidOCR

img2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")
crop_brew = img2.crop((5000, 300, 6000, 1200))
crop_brew.save("scripts/brewery_area.jpg")

engine = RapidOCR()
res, _ = engine("scripts/brewery_area.jpg")
print("=== CROP RESULTS ===")
if res:
    for item in res:
        print(" ", item[1], "at", item[0][0])
