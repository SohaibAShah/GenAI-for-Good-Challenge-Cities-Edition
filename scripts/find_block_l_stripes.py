from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")
W, H = img1.size

# Let's search horizontal bands of Sheet 1:
# Band 1: y in [0, 2000]
# Band 2: y in [2000, 4000]
# Band 3: y in [4000, 6000]
# Band 4: y in [6000, 7707]

for i, y_start in enumerate([0, 2000, 4000, 6000]):
    y_end = min(y_start + 2200, H)
    crop = img1.crop((0, y_start, W, y_end))
    res, _ = engine(crop)
    if res:
        for item in res:
            t = item[1]
            low = t.lower()
            if any(k in low for k in ["cabin", "miner", "eng. ho", "fire eng", "stage", "theatre", "theat", "block l"]):
                print(f"Band {i+1} (y={y_start}): '{t}' at {item[0][0]}")
