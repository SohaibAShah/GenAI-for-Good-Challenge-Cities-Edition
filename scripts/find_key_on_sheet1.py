from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")

# The title and key in Sanborn maps are usually in the top right or bottom right
# Let's crop x from 4500 to 6510, y from 0 to 3000
crop_key = img1.crop((4500, 0, 6510, 2500))
crop_key.save("scripts/real_sheet1_key.jpg", quality=95)

res, _ = engine("scripts/real_sheet1_key.jpg")
print("=== REAL KEY OCR ===")
if res:
    for item in res:
        print(f"  {item[0][0][1]:.0f}, {item[0][0][0]:.0f}: {item[1]}")
