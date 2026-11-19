from PIL import Image
import numpy as np

files = [
    "sources/SRC_64eab3416b2b__cape_town_2020.tif",
    "sources/SRC_1c7414e9a264__cape_town_2021.tif",
    "sources/SRC_a062e48f5968__ethekwini_north_2021.tif"
]

for fname in files:
    try:
        im = Image.open(fname)
        arr = np.array(im)
        print(f"\nFile: {fname}")
        print(f"  Size: {im.size}, Mode: {im.mode}, Shape: {arr.shape}, Dtype: {arr.dtype}")
        vals, counts = np.unique(arr, return_counts=True)
        print("  Value distribution:")
        for v, c in zip(vals, counts):
            print(f"    Val {v:3d}: {c:10,d} pixels")
    except Exception as e:
        print(f"Error {fname}: {e}")

