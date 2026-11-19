from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
result, elapse = engine("scripts/tombstone1_notes.jpg")
print(f"Detected {len(result) if result else 0} text lines:")
if result:
    for item in result[:35]:
        print(item[1], f"(score: {item[2]:.2f})")
