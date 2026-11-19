from PIL import Image
import numpy as np

# 1. Inspect Theatre number
tht = Image.open("scripts/theatre_full_box.jpg")
c_num = tht.crop((230, 100, 320, 190))
c_num.save("scripts/tht_char.jpg")

# 2. Inspect FEH building
feh = Image.open("scripts/feh_exact_box.jpg")
# What is the size and pixels of feh?
print("FEH size:", feh.size)
# Let's save a grayscale high-contrast version of feh to see any numbers or roof marks
arr_feh = np.array(feh.convert("L"))
# Print small ASCII representation of FEH
print("FEH ASCII art:")
step = 4
for y in range(0, arr_feh.shape[0], step*2):
    row = "".join("#" if arr_feh[y, x] < 120 else " " for x in range(0, arr_feh.shape[1], step))
    print(row)
