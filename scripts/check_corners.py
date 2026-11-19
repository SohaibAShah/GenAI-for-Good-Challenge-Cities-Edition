from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img = Image.open("scripts/fourth_fremont_crop.jpg")
w, h = img.size

# Let's crop 4 quadrants of fourth_fremont_crop
quads = {
    "top_left": (0, 0, int(w * 0.5), int(h * 0.5)),
    "top_right": (int(w * 0.5), 0, w, int(h * 0.5)),
    "bottom_left": (0, int(h * 0.5), int(w * 0.5), h),
    "bottom_right": (int(w * 0.5), int(h * 0.5), w, h),
}

for q_name, box in quads.items():
    q_img = img.crop(box)
    res, _ = engine(q_img)
    if res:
        print(f"\n=== {q_name} ===")
        for item in res:
            print(" ", item[1])
