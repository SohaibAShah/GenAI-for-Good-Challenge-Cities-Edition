import sys
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
for name in ["scripts/tombstone_block_l.jpg", "scripts/tombstone_theatre.jpg"]:
    print(f"=== {name} ===")
    res, _ = engine(name)
    if res:
        for r in res:
            print(f"  {r[0][0][1]:.0f}, {r[0][0][0]:.0f}: {r[1]}")
    sys.stdout.flush()
