import pymupdf

doc = pymupdf.open("sources/SRC_bcf6d961527d__PVGIS_Status_Report_2024.pdf")
print("--- PAGE 13 ---")
print(doc[12].get_text())

print("\n--- PAGE 23 ---")
print(doc[22].get_text())
