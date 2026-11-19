from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")
img2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")

# 1. Search for Brewery on sheet 2
print("Searching for Arizona Brewery on sheet 2...")
res2, _ = engine(img2)
if res2:
    for item in res2:
        text = item[1]
        box = item[0]
        if any(k in text.lower() for k in ["brewery", "arizona", "fremont", "allen", "fifth", "pipe", "inch", "water"]):
            print(f"Sheet 2: {text} at {box[0]}")

# Also search on sheet 1 for Block L and Schieffelin
print("\nSearching for Block L and Theatre on sheet 1...")
res1, _ = engine(img1)
if res1:
    for item in res1:
        text = item[1]
        box = item[0]
        if any(k in text.lower() for k in ["fire eng", "theatre", "stage", "cabin", "block l", "schieffelin", "hall"]):
            print(f"Sheet 1: {text} at {box[0]}")
