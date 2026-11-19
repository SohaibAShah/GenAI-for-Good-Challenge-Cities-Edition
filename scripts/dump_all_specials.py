from PIL import Image
from rapidocr_onnxruntime import RapidOCR

im1 = Image.open('sources/SRC_78ae4e9d8616__tombstone-1.jpg')
W, H = im1.size

# The specials list starts around x = 0.75 * W to W
# Let's crop the entire specials block with generous bounds
specials_box = (int(W * 0.70), int(H * 0.30), int(W * 0.99), int(H * 0.70))
crop = im1.crop(specials_box)
crop.save('scripts/full_specials.jpg', quality=95)

engine = RapidOCR()
res, _ = engine('scripts/full_specials.jpg')
lines = sorted(res, key=lambda x: (x[0][0][1], x[0][0][0]))
for l in lines:
    print(f"{l[0][0][0]:.0f}, {l[0][0][1]:.0f}: {l[1]}")
