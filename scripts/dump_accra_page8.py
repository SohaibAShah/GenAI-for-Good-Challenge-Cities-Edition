import pymupdf

doc = pymupdf.open("sources/SRC_f2859e17ab7b__accra.pdf")
print("--- Page 8 ---")
print(doc[7].get_text())
