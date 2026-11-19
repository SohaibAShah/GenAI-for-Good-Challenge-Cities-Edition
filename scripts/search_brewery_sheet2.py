from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")

# Search all text on sheet 2
res, _ = engine(img2)
print(f"Total detections on Sheet 2: {len(res) if res else 0}")
if res:
    matches = []
    for item in res:
        t = item[1]
        if any(k in t.lower() for k in ["brew", "beer", "bottl", "fifth", "allen", "fremont", "fourth", "sixth"]):
            matches.append((t, item[0]))
    print(f"Found {len(matches)} matching items:")
    for t, b in matches:
        print(f"  '{t}' at {b[0]}")
