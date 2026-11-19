import pymupdf

doc = pymupdf.open("sources/SRC_4a8d9f329087__kenya.pdf")
print("--- Page 12 ---")
print(doc[11].get_text())

print("\n--- Page 14 ---")
print(doc[13].get_text()[:3000])
