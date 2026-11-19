import glob
import os
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
crops = sorted(glob.glob("scripts/sheet*.jpg"))
print(f"Found {len(crops)} crops: {crops}")

for c in crops:
    res, _ = engine(c)
    if not res: continue
    matches = []
    for r in res:
        t = r[1]
        low = t.lower()
        if any(k in low for k in ["brew", "cabin", "miner", "eng", "stage", "theat", "block", "allen", "fremont", "fifth", "fourth"]):
            matches.append((t, r[0][0]))
    if matches:
        print(f"\n=== {os.path.basename(c)} ===")
        for t, b in matches:
            print(f"  {t} at {b}")
