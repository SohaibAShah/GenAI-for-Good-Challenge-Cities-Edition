import fitz

doc = fitz.open("sources/SRC_4a8d9f329087__kenya.pdf")

print("=== Limitations / Discussion on affordability & service availability ===")
for p in range(15, 20):
    text = doc[p].get_text()
    lines = text.split("\n")
    for i, l in enumerate(lines):
        if any(k in l.lower() for k in ["afford", "cost", "financial", "quality", "limitation", "barrier", "causality", "actual", "realized"]):
            print(f"P.{p+1}:", "\n  ".join(lines[max(0, i-2):min(len(lines), i+4)]))
