import pypdf
import pandas as pd

reader = pypdf.PdfReader("sources/SRC_bcf6d961527d__PVGIS_Status_Report_2024.pdf")
print(f"Total pages in PVGIS report: {len(reader.pages)}")

# Q1: A supplier quotes this report to promise less than 1% error for every roof we assess. Is that a fair reading of the calibration study, and had the updated coefficients already been rolled into the online model in the report snapshot?
# Q2: For a municipal roof, can I assume the default horizon calculation already accounts for the buildings next door? What does this report say I still need to supply?
# Q3: Can I cite the PVGIS 6 section as proof that the new public service had already launched? I see a date and a working API, but I am not sure they mean the same thing.

# Search for "horizon", "buildings next door", "less than 1%", "calibration", "PVGIS 6", "public service", "launch"
for i, page in enumerate(reader.pages):
    text = page.extract_text()
    for kw in ["horizon", "1%", "calibration", "PVGIS 6", "launch", "coefficient"]:
        if kw.lower() in text.lower():
            print(f"--- Page {i+1} mentions '{kw}' ---")
            lines = [l for l in text.split('\n') if kw.lower() in l.lower()]
            for l in lines[:3]:
                print("  ", l)
