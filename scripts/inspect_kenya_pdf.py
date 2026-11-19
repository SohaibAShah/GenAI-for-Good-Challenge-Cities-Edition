import fitz
import re

doc = fitz.open("sources/SRC_4a8d9f329087__kenya.pdf")
print("Total pages in kenya.pdf:", len(doc))

for page_num in range(len(doc)):
    text = doc[page_num].get_text()
    
    # 1. Check 79 and 307 and 29%
    if "79" in text and "307" in text:
        print(f"\n=== Page {page_num+1}: 79 and 307 ===")
        for line in text.split("\n"):
            if "79" in line or "307" in line or "urban" in line.lower():
                print("  ", line)

    # 2. Check electricity and under-five mortality
    if "electricity" in text.lower() or "under-five" in text.lower() or "sdg" in text.lower():
        lines = [l for l in text.split("\n") if any(k in l.lower() for k in ["electricity", "under-five", "mortality", "correlation", "spearman", "pearson", "sdg"])]
        if len(lines) > 2:
            print(f"\n=== Page {page_num+1}: SDG / Electricity / Mortality ===")
            print("\n".join(lines[:8]))
            
    # 3. Check pragmatic scenario vs walking only
    if "pragmatic" in text.lower():
        lines = [l for l in text.split("\n") if any(k in l.lower() for k in ["pragmatic", "walking", "mean", "travel time", "scenario", "outside two", "within one", "hour"])]
        if len(lines) > 3:
            print(f"\n=== Page {page_num+1}: Pragmatic Scenario ===")
            print("\n".join(lines[:12]))
