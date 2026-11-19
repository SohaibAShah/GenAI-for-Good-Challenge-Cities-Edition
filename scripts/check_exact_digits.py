from PIL import Image
import numpy as np

# Let's inspect the images feh_exact_box and theatre_full
feh = Image.open("scripts/feh_exact_box.jpg")
tht = Image.open("scripts/theatre_full.jpg")
print("FEH size:", feh.size)
print("Theatre size:", tht.size)

# Also let's check what numbers are on Stage vs Theatre
# In stage_part.jpg, Stage had '2'
# What was the number on Theatre?
# Let's crop tightly around (100, 0, 300, 150) of theatre_full.jpg
tht_num = tht.crop((100, 0, 300, 150))
tht_num.save("scripts/tht_num_crop.jpg")

from rapidocr_onnxruntime import RapidOCR
engine = RapidOCR()
res_n, _ = engine("scripts/tht_num_crop.jpg")
print("Theatre number crop OCR:", res_n)

# And in feh: let's check the corners of feh for roof symbols (X or circle) and storey number
res_feh_all, _ = engine("scripts/feh_exact_box.jpg")
print("FEH all detections:", res_feh_all)
