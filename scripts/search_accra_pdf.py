import pymupdf

doc = pymupdf.open("sources/SRC_f2859e17ab7b__accra.pdf")
print(f"Total pages: {len(doc)}")

for p in range(len(doc)):
    text = doc[p].get_text()
    if "Table 4" in text or "Table 3" in text or "physical health" in text:
        print(f"\n==================== Page {p+1} ====================")
        for line in text.split('\n'):
            if any(k in line.lower() for k in ["physical health", "improved", "table 4", "table 3", "children to play", "distance", "150", "not suitable"]):
                print(f"  {line}")
