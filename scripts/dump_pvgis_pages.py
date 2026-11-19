import pymupdf

doc = pymupdf.open("sources/SRC_bcf6d961527d__PVGIS_Status_Report_2024.pdf")

def dump_pages(pages):
    for p in pages:
        print(f"\n==================== PAGE {p} ====================")
        print(doc[p-1].get_text())

# Pages 5 to 15 cover executive summary, section 3.1, table 2, missing data
dump_pages([5, 8, 9, 10, 11, 12, 13, 14, 15])
