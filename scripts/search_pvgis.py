import fitz # PyMuPDF
import re

doc = fitz.open("sources/SRC_bcf6d961527d__PVGIS_Status_Report_2024.pdf")
print(f"Total pages: {len(doc)}")

full_text = []
for i, page in enumerate(doc):
    t = page.get_text()
    full_text.append((i+1, t))

print("Searching PVGIS text for key terms...")
keywords = ["missing", "radiation", "european share", "69%", "54%", "percentage point", "coverage", "operational", "reanalysis", "era5", "sarah"]

for page_num, text in full_text:
    for kw in keywords:
        if kw in text.lower():
            print(f"\n[Page {page_num}] match for '{kw}':")
            for line in text.split('\n'):
                if kw in line.lower() or any(w in line.lower() for w in ["69", "54", "radiation", "share", "missing"]):
                    print(f"  {line}")
