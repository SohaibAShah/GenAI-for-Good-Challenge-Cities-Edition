from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")

# Crop around the pipes on sheet 2: x in [600, 1600], y in [3500, 6000]
crop_pipes = img2.crop((600, 3500, 1600, 6000))
crop_pipes.save("scripts/tombstone_pipes_detail.jpg")
res, _ = engine("scripts/tombstone_pipes_detail.jpg")
print("=== PIPES ON SHEET 2 ===")
if res:
    for item in res:
        print(" ", item[1], f"at {item[0][0]}")
