from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")

# Sheet 1 has insets / specials on the bottom and left
# Let's check sections:
# Top left: (0, 0, 3500, 3500)
# Bottom left: (0, 3500, 3500, 7707)
# Bottom right: (3500, 3500, 6510, 7707)

for name, box in [
    ("bot_left", (0, 3500, 3500, 7707)),
    ("bot_right", (3500, 3500, 6510, 7707)),
    ("top_left", (0, 0, 3500, 3500))
]:
    c = img1.crop(box)
    res, _ = engine(c)
    if res:
        matches = [r[1] for r in res if any(k in r[1].lower() for k in ["cabin", "miner", "eng. ho", "fire eng", "theatre", "stage", "schieffelin"])]
        if matches:
            print(f"=== {name} MATCHES ===")
            for m in matches:
                print(" ", m)
