import fitz

doc = fitz.open("sources/SRC_4a8d9f329087__kenya.pdf")

print("=== TABLE 2 & TABLE 3 in kenya.pdf ===")
for p in range(len(doc)):
    text = doc[p].get_text()
    if "Table 2." in text or "Table 3." in text:
        print(f"\n--- PAGE {p+1} ---")
        print(text)
