import fitz

doc = fitz.open("sources/SRC_f2859e17ab7b__accra.pdf")

print("=== SEARCHING 83.8 and 33.6 ===")
for page_num in range(len(doc)):
    text = doc[page_num].get_text()
    if "83.8" in text or "33.6" in text:
        print(f"Page {page_num+1}:")
        for line in text.split("\n"):
            if "83.8" in line or "33.6" in line or "depletion" in line or "loss" in line or "perceiv" in line or "reduc" in line:
                print("  ", line)

print("\n=== SEARCHING TABLE 7 / TABLE 8: HOME GREENING & HIGH INCOME ===")
for page_num in range(len(doc)):
    text = doc[page_num].get_text()
    if "Table 7" in text or "Table 8" in text:
        print(f"Page {page_num+1} has Table:")
        lines = text.split("\n")
        for i, l in enumerate(lines):
            if "high-income" in l.lower() or "high income" in l.lower() or "district" in l.lower() and "income" in l.lower():
                print("  Context:", "\n  ".join(lines[max(0, i-2):min(len(lines), i+8)]))

print("\n=== SEARCHING GREEN SPACE AT HOME TYPES ===")
for page_num in range(len(doc)):
    text = doc[page_num].get_text()
    if "Table 3" in text or "home" in text and "green" in text and "type" in text:
        lines = text.split("\n")
        for i, l in enumerate(lines):
            if any(k in l.lower() for k in ["potted", "garden", "lawn", "tree", "types of green"]):
                print(f"Page {page_num+1} line {i}:", "\n  ".join(lines[max(0, i-2):min(len(lines), i+8)]))
