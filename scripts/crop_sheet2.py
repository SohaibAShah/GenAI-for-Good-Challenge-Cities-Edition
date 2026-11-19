from PIL import Image
from rapidocr_onnxruntime import RapidOCR

im2 = Image.open('sources/SRC_cd7894632d0a__tombstone-2.jpg')
W, H = im2.size

# Let's crop into 4 quadrants
quads = {
    'sheet2_top_left': (0, 0, int(W * 0.55), int(H * 0.55)),
    'sheet2_top_right': (int(W * 0.45), 0, W, int(H * 0.55)),
    'sheet2_bottom_left': (0, int(H * 0.45), int(W * 0.55), H),
    'sheet2_bottom_right': (int(W * 0.45), int(H * 0.45), W, H)
}

for name, box in quads.items():
    c = im2.crop(box)
    c.save(f'scripts/{name}.jpg', quality=85)
