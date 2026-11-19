from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")

# Search Sheet 2 for Brewery
res, _ = engine(img2)
if res:
    for item in res:
        text = item[1]
        if any(k in text.lower() for k in ["brew", "arizona", "beer"]):
            print(f"Brewery match: '{text}' at {item[0][0]}")
