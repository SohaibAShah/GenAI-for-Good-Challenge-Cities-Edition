from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
res, _ = engine('scripts/sheet2_bottom_left.jpg')

# Let's print all lines from sheet2_bottom_left
lines = sorted(res, key=lambda x: (x[0][0][1], x[0][0][0]))
for l in lines:
    t = l[1]
    box = l[0]
    print(f"{box[0][0]:.0f}, {box[0][1]:.0f}: {t}")
