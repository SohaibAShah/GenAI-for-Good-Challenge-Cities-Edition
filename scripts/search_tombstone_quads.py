from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()

# On Sanborn map sheets, the notes (Water Facilities, Fire Dept) are usually on sheet 1
# Let's inspect different quadrants of sheet 1
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")
w, h = img1.size

# Let's crop 4 quadrants of sheet 1
quads = {
    "top_left": (0, 0, int(w * 0.5), int(h * 0.5)),
    "top_right": (int(w * 0.5), 0, w, int(h * 0.5)),
    "bottom_left": (0, int(h * 0.5), int(w * 0.5), h),
    "bottom_right": (int(w * 0.5), int(h * 0.5), w, h),
}

for q_name, box in quads.items():
    q_img = img1.crop(box)
    res, _ = engine(q_img)
    if res:
        texts = [item[1] for item in res]
        matches = [t for t in texts if any(k in t.lower() for k in ["water", "fire", "hose", "pipe", "cart", "engine", "huachuca", "hydrant", "block l", "theatre", "stage"])]
        if matches:
            print(f"\n=== MATCHES IN {q_name} ===")
            for m in matches:
                print("  ", m)
