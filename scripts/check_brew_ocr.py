from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
res, _ = engine("scripts/tombstone_brew_zoom.jpg")
print("=== BREWERY ZOOM OCR ===")
if res:
    for item in res:
        print(" ", item[1], "at", item[0][0])
