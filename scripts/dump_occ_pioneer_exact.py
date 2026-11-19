from PIL import Image
from rapidocr_onnxruntime import RapidOCR

im = Image.open('sources/SRC_cd7894632d0a__tombstone-2.jpg')
W, H = im.size

# In task-1335:
# Occidental was at (1222, 1594) inside sheet2_bottom_left
# Pioneer was at (1767, 2508) inside sheet2_bottom_left
# Let's crop a box in sheet2 around these coordinates
# Remember sheet2_bottom_left was cropped from (0, int(H * 0.45), int(W * 0.55), H)
y_offset = int(H * 0.45)
# So in full sheet2:
# Occidental: x ~ 1222, y ~ 0.45*7707 + 1594 = 3468 + 1594 = 5062
# Pioneer: x ~ 1767, y ~ 3468 + 2508 = 5976

crop_occ = im.crop((500, 4500, 3000, 6500))
crop_occ.save('scripts/occ_pioneer_full.jpg', quality=95)

engine = RapidOCR()
res, _ = engine('scripts/occ_pioneer_full.jpg')
lines = sorted(res, key=lambda x: (x[0][0][1], x[0][0][0]))
for l in lines:
    t = l[1]
    print(f"{l[0][0][0]:.0f}, {l[0][0][1]:.0f}: {t}")
