import pymupdf

doc = pymupdf.open("sources/SRC_4a8d9f329087__kenya.pdf")
for p in range(len(doc)):
    text = doc[p].get_text()
    if "ownership" in text.lower() or "asset" in text.lower():
        for line in text.split('\n'):
            if any(k in line.lower() for k in ["garissa", "wajir", "ownership", "asset", "car", "motorcycle", "bicycle"]):
                print(f"[P{p+1}] {line}")
