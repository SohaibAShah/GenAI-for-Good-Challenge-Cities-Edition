import fitz

doc = fitz.open("sources/SRC_f2859e17ab7b__accra.pdf")
print("=== TABLE 5 ===")
for page_num in range(len(doc)):
    text = doc[page_num].get_text()
    if "Table 5" in text:
        print(f"Page {page_num+1}:")
        print(text)
