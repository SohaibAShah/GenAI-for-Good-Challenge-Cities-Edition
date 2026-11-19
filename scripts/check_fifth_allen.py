from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")

# Allen Street is at y=4890, Fremont is at y=2730
# Let's crop between Allen and Fremont: x in [2000, 5000], y in [2500, 5500]
# Fifth street should be in the middle of sheet 2
crop_fifth_allen = img2.crop((2000, 2500, 5000, 5500))
crop_fifth_allen.save("scripts/fifth_allen_area.jpg")

res, _ = engine("scripts/fifth_allen_area.jpg")
print("=== FIFTH & ALLEN AREA OCR ===")
if res:
    for item in res:
        t = item[1]
        if any(k in t.lower() for k in ["brew", "beer", "saloon", "fifth", "5th", "allen", "fremont", "adobe", "brick", "frame"]):
            print(" ", t, "at", item[0][0])
