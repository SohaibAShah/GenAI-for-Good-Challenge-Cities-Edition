import pymupdf

doc = pymupdf.open("sources/SRC_4a8d9f329087__kenya.pdf")
print("--- Page 8 ---")
print(doc[7].get_text())
