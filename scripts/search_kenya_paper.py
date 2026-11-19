import pymupdf

doc = pymupdf.open("sources/SRC_4a8d9f329087__kenya.pdf")
print(f"Total pages: {len(doc)}")

for p in range(len(doc)):
    text = doc[p].get_text()
    if "Table 2" in text or "Garissa" in text or "Scenario 7" in text:
        for line in text.split('\n'):
            if any(k in line.lower() for k in ["table 2", "garissa", "wajir", "mandera", "samburu", "west pokot", "scenario 7"]):
                print(f"[P{p+1}] {line}")
