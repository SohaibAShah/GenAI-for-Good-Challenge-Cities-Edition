from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")

res, _ = engine(img1)
print(f"Total detections on Sheet 1: {len(res) if res else 0}")
if res:
    matches = []
    for item in res:
        t = item[1]
        if any(k in t.lower() for k in ["fire", "eng", "block", "cabin", "stage", "theatre", "schieffelin", "scheffelin", "fourth", "fremont"]):
            matches.append((t, item[0]))
    print(f"Found {len(matches)} matching items on Sheet 1:")
    for t, b in matches:
        print(f"  '{t}' at {b[0]}")
