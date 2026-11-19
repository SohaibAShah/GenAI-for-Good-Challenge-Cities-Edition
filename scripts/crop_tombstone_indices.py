from PIL import Image

im1 = Image.open('sources/SRC_78ae4e9d8616__tombstone-1.jpg')
W, H = im1.size

# Let's crop right side / top right / center
crops = {
    'sheet1_top_right': (int(W * 0.65), 0, W, int(H * 0.4)),
    'sheet1_mid_right': (int(W * 0.65), int(H * 0.35), W, int(H * 0.7)),
    'sheet1_center': (int(W * 0.25), int(H * 0.25), int(W * 0.75), int(H * 0.65)),
    'sheet1_bottom_right': (int(W * 0.65), int(H * 0.65), W, H)
}

for name, box in crops.items():
    c = im1.crop(box)
    c.save(f'scripts/{name}.jpg', quality=85)
    print(f"Saved {name}")
