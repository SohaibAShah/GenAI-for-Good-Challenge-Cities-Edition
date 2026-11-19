import fitz

doc = fitz.open("sources/SRC_4007ccef1d66__burgos.pdf")
print("=== Pavement Width Details in burgos.pdf ===")

for page_num in range(len(doc)):
    text = doc[page_num].get_text()
    if "CA.3" in text or "CA.4" in text or "CA3" in text or "CA4" in text or "pavement" in text.lower() and "width" in text.lower() or "sidewalk" in text.lower() and "width" in text.lower():
        lines = text.split("\n")
        for i, l in enumerate(lines):
            if any(k in l.lower() for k in ["ca.3", "ca.4", "ca3", "ca4", "sidewalk", "pavement", "width", "1.80", "1.50"]):
                print(f"P.{page_num+1}:", "\n  ".join(lines[max(0, i-2):min(len(lines), i+5)]))
