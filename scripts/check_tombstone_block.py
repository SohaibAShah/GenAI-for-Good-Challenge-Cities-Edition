from PIL import Image
from rapidocr_onnxruntime import RapidOCR

im = Image.open('scripts/sheet2_bottom_left.jpg')
# Let's crop wider around Occidental and Pioneer
# Occidental was at y=617, Pioneer at y=1512 inside sheet2_bottom_left
# Let's crop from y=200 to y=2000, x=200 to x=3200
crop = im.crop((200, 200, 3200, 2000))
crop.save('scripts/occidental_pioneer_wide.jpg', quality=95)

engine = RapidOCR()
res, _ = engine('scripts/occidental_pioneer_wide.jpg')
lines = sorted(res, key=lambda x: (x[0][0][1], x[0][0][0]))
for l in lines:
    t = l[1]
    low = t.lower()
    if any(k in low for k in ['street', 'st', 'block', 'allen', 'fremont', 'tough', 'fourth', '4th', 'fifth', '5th', '6th', 'sixth', 'occidental', 'pioneer', 'hotel', 'livery']):
        print(f"  {l[0][0][0]:.0f}, {l[0][0][1]:.0f}: {t}")
