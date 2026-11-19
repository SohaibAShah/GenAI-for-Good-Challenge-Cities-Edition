import pymupdf

doc = pymupdf.open("sources/SRC_bcf6d961527d__PVGIS_Status_Report_2024.pdf")

# Search for conclusions and user assistance
for p in range(len(doc)):
    text = doc[p].get_text()
    if "conclusion" in text.lower() or "assistance" in text.lower() or "functional mailbox" in text.lower() or "emails" in text.lower():
        print(f"\n==================== Page {p+1} ====================")
        for line in text.split('\n'):
            if any(k in line.lower() for k in ["conclusion", "hit", "visitor", "million", "email", "api", "assistance", "request"]):
                print(f"  {line}")
