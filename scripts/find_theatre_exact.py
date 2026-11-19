from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")
res, _ = engine(img1)
if res:
    for item in res:
        t = item[1]
        b = item[0]
        if any(k in t.lower() for k in ["theatre", "theater", "stage", "schieffelin", "scheffelin"]):
            print(f"Match: '{t}' at {b[0]}")
