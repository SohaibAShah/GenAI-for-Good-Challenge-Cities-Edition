from rapidocr_onnxruntime import RapidOCR
engine = RapidOCR()
res, _ = engine('scripts/sheet1_key.jpg')
if res:
    for r in res:
        print(f"Key: {r[1]} at {r[0][0]}")
