from PIL import Image
from rapidocr_onnxruntime import RapidOCR

im = Image.open('sources/SRC_cd7894632d0a__tombstone-2.jpg')
W, H = im.size

# Bottom left quadrant has Occidental and Pioneer
# Let's crop the whole bottom-left quadrant again and search for all single digits or numbers
# or words near Occidental
bl = im.crop((0, int(H * 0.4), int(W * 0.55), H))
bl.save('scripts/bl_quad.jpg', quality=95)

engine = RapidOCR()
res, _ = engine('scripts/bl_quad.jpg')
for r in res:
    t = r[1].strip()
    # Check for block or isolated numbers
    if 'block' in t.lower() or t in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14']:
        print(f"Number/Block: '{t}' at {r[0][0]}")
    if any(st in t.lower() for st in ['allen', 'fremont', 'tough', 'fourth', 'fifth', '4th', '5th']):
        print(f"Street: '{t}' at {r[0][0]}")
