import pypdf

reader = pypdf.PdfReader("sources/SRC_bcf6d961527d__PVGIS_Status_Report_2024.pdf")
for page_num in [18, 19, 20, 21, 22, 23]:
    print("="*60)
    print(f"PAGE {page_num}:")
    print(reader.pages[page_num - 1].extract_text())
