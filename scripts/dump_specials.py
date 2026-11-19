from rapidocr_onnxruntime import RapidOCR
engine = RapidOCR()
result, _ = engine('scripts/sheet1_mid_right.jpg')
for r in result:
    print(r[1])
