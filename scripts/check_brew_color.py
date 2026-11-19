from PIL import Image
import numpy as np

img2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")
crop_brew = img2.crop((4500, 300, 6200, 1500))
crop_brew.save("scripts/tombstone_brew_zoom.jpg")

# Also let's check RGB color distribution in the crop
arr = np.array(crop_brew)
# Check dominant colors that are not white/paper
# Paper is usually around (230, 220, 200)
# Pink/Red is high R, lower G, B
# Yellow is high R, high G, low B
# Adobe / Olive is around (180, 160, 120)
# Blue is high B
print("Brewery crop size:", crop_brew.size)
