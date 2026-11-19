from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
im2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")
W, H = im2.size

# Slices of Sheet 2
for i, y_start in enumerate([0, 2000, 4000, 5500]):
    y_end = min(y_start + 2500, H)
    crop = im2.crop((0, y_start, W, y_end))
    res, _ = engine(crop)
    if res:
        for r in res:
            t = r[1]
            low = t.lower()
            if any(w in low for w in ["miner", "cabin", "eng", "fire", "stage", "theat", "block l", "block"]):
                bx = r[0][0][0]
                by = r[0][0][1] + y_start
                print(f"Sheet 2 y={y_start}: '{t}' at ({bx:.0f}, {by:.0f})")
