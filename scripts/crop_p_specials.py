from PIL import Image

im1 = Image.open('sources/SRC_78ae4e9d8616__tombstone-1.jpg')
W, H = im1.size

# Let's crop right side where P and specials are
p_box = (int(W * 0.75), int(H * 0.35), int(W * 0.95), int(H * 0.65))
im1.crop(p_box).save('scripts/specials_crop.jpg', quality=95)
print("Saved specials_crop.jpg")
