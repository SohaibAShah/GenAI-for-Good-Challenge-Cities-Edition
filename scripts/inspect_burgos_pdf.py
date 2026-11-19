import fitz
import re

doc = fitz.open("sources/SRC_4007ccef1d66__burgos.pdf")
print("Total pages in burgos.pdf:", len(doc))

# Let's search across all pages
for page_num in range(len(doc)):
    text = doc[page_num].get_text()
    
    # 1. Checklist counts / critical vs non-critical
    if "checklist" in text.lower() or "critical" in text.lower():
        lines = [l for l in text.split("\n") if any(k in l.lower() for k in ["critical", "requirement", "indicator", "item", "checklist"])]
        if len(lines) > 3:
            print(f"\n--- Page {page_num+1} Checklist/Critical lines ---")
            print("\n".join(lines[:12]))
            
    # 2. Seat height
    if "0.45" in text or "seat" in text.lower() and "height" in text.lower():
        lines = [l for l in text.split("\n") if any(k in l.lower() for k in ["seat", "height", "0.45", "cm", "bench"])]
        if lines:
            print(f"\n--- Page {page_num+1} Seat height ---")
            print("\n".join(lines[:6]))

    # 3. Glass marking
    if "stripe" in text.lower() or "glass" in text.lower() and "mark" in text.lower():
        lines = [l for l in text.split("\n") if any(k in l.lower() for k in ["glass", "stripe", "band", "visual", "horizontal"])]
        if lines:
            print(f"\n--- Page {page_num+1} Glass markings ---")
            print("\n".join(lines[:6]))

    # 4. Tree pits / manhole
    if "tree" in text.lower() and "pit" in text.lower() or "manhole" in text.lower():
        lines = [l for l in text.split("\n") if any(k in l.lower() for k in ["tree", "pit", "manhole", "cover"])]
        if lines:
            print(f"\n--- Page {page_num+1} Tree pits / manholes ---")
            print("\n".join(lines[:6]))
            
    # 5. Displays and audible announcements
    if "audible" in text.lower() or "audio" in text.lower() or "display" in text.lower() and "announcement" in text.lower():
        lines = [l for l in text.split("\n") if any(k in l.lower() for k in ["display", "audible", "audio", "announcement", "braille"])]
        if lines:
            print(f"\n--- Page {page_num+1} Audio / Displays ---")
            print("\n".join(lines[:6]))
