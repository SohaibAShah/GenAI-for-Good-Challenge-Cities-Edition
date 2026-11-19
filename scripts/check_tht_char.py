from PIL import Image
import numpy as np

tht = Image.open("scripts/tht_char.jpg").convert("L")
arr = np.array(tht)
print("Theatre char shape:", arr.shape)
for y in range(0, arr.shape[0], 4):
    row = "".join("#" if arr[y, x] < 120 else " " for x in range(0, arr.shape[1], 2))
    print(row)
