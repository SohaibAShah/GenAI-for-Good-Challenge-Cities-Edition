import cv2
from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()

# Let's inspect Sheet 1 and Sheet 2 in tiles
for sheet_num, path in [(1, "sources/SRC_78ae4e9d8616__tombstone-1.jpg"), (2, "sources/SRC_cd7894632d0a__tombstone-2.jpg")]:
    im = Image.open(path)
    W, H = im.size
    print(f"=== SEARCHING SHEET {sheet_num} FOR STAGE & THEATRE ===")
    # Tile size 2500 x 2500 with overlap 500
    for y in range(0, H, 2000):
        for x in range(0, W, 2000):
            box = (x, y, min(x + 2500, W), min(y + 2500, H))
            crop = im.crop(box)
            res, _ = engine(crop)
            if res:
                for r in res:
                    t = r[1]
                    low = t.lower()
                    if any(w in low for w in ["stage", "theat", "cabin", "miner", "eng. ho", "block l"]):
                        # translate to full coordinates
                        bx = r[0][0][0] + x
                        by = r[0][0][1] + y
                        print(f"  Sheet {sheet_num} at ({bx:.0f}, {by:.0f}): '{t}'")
