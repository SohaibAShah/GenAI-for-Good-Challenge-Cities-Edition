from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
# Let's inspect the entire sheet2_bottom_left.jpg result
res, _ = engine('scripts/sheet2_bottom_left.jpg')
for r in res:
    t = r[1]
    low = t.lower()
    if any(st in low for st in ['allen', 'fremont', 'tough', 'fourth', 'fifth', '4th', '5th', 'st.', 'street']):
        print(f"Text: '{t}' at y={r[0][0][1]:.0f}, x={r[0][0][0]:.0f}")
