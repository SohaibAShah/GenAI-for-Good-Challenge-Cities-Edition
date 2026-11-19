#!/usr/bin/env python3
import fitz # PyMuPDF
from pathlib import Path

pdf_path = Path("/home/syed/PhD/Zindigi_Cities/sources/SRC_78771532494d__Kenya_Road_Safety_Report_Excerpt.pdf")
doc = fitz.open(pdf_path)

queries = [
    "tweet",
    "curfew",
    "77",
    "leaflet",
    "matatu",
    "25%",
    "telematics",
    "crowdsourc"
]

for page_idx in range(len(doc)):
    text = doc[page_idx].get_text()
    for q in queries:
        if q.lower() in text.lower():
            print(f"=== Page {page_idx + 1} (match '{q}') ===")
            for line in text.split('\n'):
                if any(k in line.lower() for k in ["tweet", "crash", "curfew", "77", "leaflet", "matatu", "telematics", "25%", "pilot", "gps", "stop"]):
                    print("  ", line.strip())
