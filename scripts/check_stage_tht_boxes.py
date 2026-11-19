from PIL import Image
import numpy as np

im = Image.open("scripts/exact_stage_theatre.jpg")
# Let's crop right around the labels "Stage." and "THEATRE"
# Stage was at y ~ 354, x ~ 376
# Theatre was at y ~ 618, x ~ 414
# Let's crop around Stage: (300, 250, 500, 450)
c_stage = im.crop((300, 250, 500, 450))
c_stage.save("scripts/stage_box.jpg")

# Let's crop around Theatre: (300, 500, 550, 750)
c_theatre = im.crop((300, 500, 550, 750))
c_theatre.save("scripts/theatre_box.jpg")

from rapidocr_onnxruntime import RapidOCR
engine = RapidOCR()
print("Stage box:", engine("scripts/stage_box.jpg")[0])
print("Theatre box:", engine("scripts/theatre_box.jpg")[0])
