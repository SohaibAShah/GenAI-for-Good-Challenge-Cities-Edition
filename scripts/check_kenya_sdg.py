import fitz

doc = fitz.open("sources/SRC_4a8d9f329087__kenya.pdf")

print("=== Correlation results for 10 SDG indicators ===")
for p in range(len(doc)):
    text = doc[p].get_text()
    if "correlation" in text.lower() and ("p-value" in text.lower() or "significant" in text.lower() or "spearman" in text.lower() or "table" in text.lower()):
        for line in text.split("\n"):
            if any(k in line.lower() for k in ["correlation", "significant", "under-five", "electricity", "p-value", "coefficient", "p = ", "p <", "p>"]):
                print(f"P.{p+1}: {line}")
