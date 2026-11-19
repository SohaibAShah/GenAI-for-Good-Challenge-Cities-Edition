from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
quads = ['sheet2_top_left.jpg', 'sheet2_top_right.jpg', 'sheet2_bottom_left.jpg', 'sheet2_bottom_right.jpg']

for q in quads:
    print(f"=== {q} ===")
    res, _ = engine(f'scripts/{q}')
    if res:
        for r in res:
            t = r[1]
            low = t.lower()
            if any(k in low for k in ['pioneer', 'occidental', 'allen', 'fremont', 'tough', 'fourth', 'fifth', 'sixth', 'block', 'hotel', 'livery']):
                print(f"  {t}")
