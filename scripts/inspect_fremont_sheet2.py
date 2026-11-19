from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")

# Fremont Street on Sheet 2:
# Let's search across Sheet 2 for text containing "pipe" or "fremont"
# and get their exact bounding boxes
res2, _ = engine(img2)
fremont_items = []
if res2:
    for item in res2:
        text = item[1]
        box = item[0]
        if any(k in text.lower() for k in ["fremont", "pipe", "inch", "water", "huachuca", "brewery"]):
            fremont_items.append((text, box))
            print(f"Found: '{text}' at {box}")
