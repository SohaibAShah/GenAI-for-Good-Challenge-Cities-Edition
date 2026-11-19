from PIL import Image
from rapidocr_onnxruntime import RapidOCR

im = Image.open('scripts/sheet2_bottom_left.jpg')
W, H = im.size

# The block is between y=1000 and y=3200, x=800 to x=3500
crop_block = im.crop((800, 1000, 3500, 3200))
crop_block.save('scripts/block_occidental_pioneer.jpg', quality=95)

engine = RapidOCR()
res, _ = engine('scripts/block_occidental_pioneer.jpg')
lines = sorted(res, key=lambda x: (x[0][0][1], x[0][0][0]))
for l in lines:
    t = l[1]
    low = t.lower()
    if any(k in low for k in ['street', 'st.', 'allen', 'fremont', 'tough', 'fourth', 'fifth', 'block', 'hotel', 'livery', 'occidental', 'pioneer']):
        print(f"  {l[0][0][0]:.0f}, {l[0][0][1]:.0f}: {t}")
