import pymupdf

doc = pymupdf.open("sources/SRC_bcf6d961527d__PVGIS_Status_Report_2024.pdf")

def dump_pages(pages):
    for p in pages:
        print(f"\n==================== PAGE {p} ====================")
        print(doc[p-1].get_text())

# Pages 11, 12, 13, 20, 21, 22
dump_pages([10, 11, 12, 19, 20, 21, 22])
