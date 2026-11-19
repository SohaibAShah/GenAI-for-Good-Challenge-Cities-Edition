from PIL import Image
from rapidocr_onnxruntime import RapidOCR

im = Image.open('sources/SRC_cd7894632d0a__tombstone-2.jpg')

# Block 4 is around x in [500, 3000], y in [4500, 6500]
# Let's crop margins:
# North of block (y: 4000 to 4800, x: 500 to 3000)
# South of block (y: 6200 to 7000, x: 500 to 3000)
# West of block (x: 100 to 900, y: 4500 to 6500)
# East of block (x: 2700 to 3600, y: 4500 to 6500)

margins = {
    'north': (500, 4000, 3000, 4800),
    'south': (500, 6200, 3000, 7000),
    'west': (100, 4500, 900, 6500),
    'east': (2700, 4500, 3600, 6500)
}

engine = RapidOCR()
for m, box in margins.items():
    c = im.crop(box)
    res, _ = engine(c)
    print(f"=== Margin: {m} ===")
    if res:
        for r in res:
            t = r[1]
            if any(k in t.lower() for k in ['st', 'street', 'allen', 'fremont', 'tough', 'fourth', 'fifth', '4th', '5th', '6th', 'safford']):
                print(f"  {t}")
