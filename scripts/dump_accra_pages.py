import pymupdf

doc = pymupdf.open("sources/SRC_f2859e17ab7b__accra.pdf")
print("--- Page 9 ---")
print(doc[8].get_text())

print("\n--- Page 10 ---")
print(doc[9].get_text())
