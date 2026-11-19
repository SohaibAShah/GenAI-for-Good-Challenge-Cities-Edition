from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")
img2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")

# Search Sheet 1
print("=== SEARCHING SHEET 1 ===")
res1, _ = engine(img1)
if res1:
    for item in res1:
        text = item[1]
        low = text.lower()
        if any(w in low for w in ["miner", "cabin", "eng. ho", "fire eng", "block l"]):
            print(f"Sheet 1: {text} at {item[0][0]}")

# Search Sheet 2
print("=== SEARCHING SHEET 2 ===")
res2, _ = engine(img2)
if res2:
    for item in res2:
        text = item[1]
        low = text.lower()
        if any(w in low for w in ["miner", "cabin", "eng. ho", "fire eng", "block l"]):
            print(f"Sheet 2: {text} at {item[0][0]}")
