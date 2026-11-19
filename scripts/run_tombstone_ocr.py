from rapidocr_onnxruntime import RapidOCR
from PIL import Image
import os

engine = RapidOCR()

crops = [
    'sheet1_top_left.jpg',
    'sheet1_top_mid.jpg',
    'sheet1_bottom_left.jpg',
    'sheet1_key.jpg',
    'sheet1_top_right.jpg',
    'sheet1_mid_right.jpg',
    'sheet1_bottom_right.jpg'
]

for c in crops:
    path = f'scripts/{c}'
    if not os.path.exists(path): continue
    print(f"=== OCR for {c} ===")
    result, elapse = engine(path)
    if result:
        for line in result:
            text = line[1]
            score = line[2]
            if score > 0.5:
                # check for keywords
                low = text.lower()
                if any(k in low for k in ['street', 'pave', 'sidewalk', 'scale', 'inch', 'feet', 'water', 'hose', 'pioneer', 'occidental', 'gas', 'hall', 'asterisk', 'key', 'index', 'specials', 'green']):
                    print(f"  {text} (score={score:.2f})")
