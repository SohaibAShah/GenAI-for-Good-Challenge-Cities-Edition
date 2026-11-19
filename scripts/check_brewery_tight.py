from PIL import Image
from rapidocr_onnxruntime import RapidOCR
import numpy as np

img = Image.open("scripts/brewery_exact.jpg")
tight_brew = img.crop((150, 300, 500, 700))
tight_brew.save("scripts/brewery_tight.jpg")

engine = RapidOCR()
res, _ = engine("scripts/brewery_tight.jpg")
print("=== TIGHT BREWERY OCR ===")
if res:
    for item in res:
        print(" ", item[1])

arr = np.array(tight_brew)
# Histogram of RGB
print("Crop shape:", arr.shape)
# Sample center pixels
h, w, _ = arr.shape
center_pixels = arr[int(h*0.3):int(h*0.7), int(w*0.3):int(w*0.7)].reshape(-1, 3)
mean_c = center_pixels.mean(axis=0)
print("Center pixels mean RGB:", mean_c)
