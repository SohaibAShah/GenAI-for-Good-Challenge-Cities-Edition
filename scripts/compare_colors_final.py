from PIL import Image
import numpy as np

im2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")

# 1. Miners Cabins in Block L
# In exact_block_l: cabins around x in [1300, 1600], y in [500, 800]
# Translate to sheet 2: x in [3500, 3800], y in [7100, 7400]
c_cabins = im2.crop((3500, 7100, 3800, 7400))
# 2. Fire Eng Ho: x in [3800, 4000], y in [7000, 7160]
c_feh = im2.crop((3800, 7000, 4000, 7160))
# 3. Brewery (Adobe): x in [4100, 4400], y in [5100, 5400]
c_brew = im2.crop((4100, 5100, 4400, 5400))
# 4. Pioneer Livery (Yellow / Frame): around x in [2500, 3000], y in [5500, 6000]
c_pioneer = im2.crop((2500, 5500, 3000, 6000))

for name, crop in [("Cabins", c_cabins), ("FEH", c_feh), ("Brewery", c_brew), ("Pioneer", c_pioneer)]:
    arr = np.array(crop).reshape(-1, 3)
    colored = arr[(arr.max(axis=1) - arr.min(axis=1) > 20) & (arr.min(axis=1) > 40)]
    mean_rgb = colored.mean(axis=0) if len(colored) > 0 else [0, 0, 0]
    print(f"{name:10s} mean colored RGB: {mean_rgb[0]:.1f}, {mean_rgb[1]:.1f}, {mean_rgb[2]:.1f}")
