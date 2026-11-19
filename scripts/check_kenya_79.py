import fitz

doc = fitz.open("sources/SRC_4a8d9f329087__kenya.pdf")

print("=== Searching for 79 and 29% ===")
for p in range(len(doc)):
    text = doc[p].get_text()
    if "79" in text and ("29%" in text or "29 %" in text or "urban" in text.lower()):
        lines = text.split("\n")
        for i, l in enumerate(lines):
            if "79" in l and any(k in l.lower() for k in ["urban", "centr", "area", "29"]):
                print(f"P.{p+1}:", "\n  ".join(lines[max(0, i-2):min(len(lines), i+4)]))
