#!/usr/bin/env python3
import fitz

doc = fitz.open("/home/syed/PhD/Zindigi_Cities/sources/SRC_78771532494d__Kenya_Road_Safety_Report_Excerpt.pdf")

pages_to_dump = [8, 9, 10, 16, 17, 18, 24, 25, 26, 27]

for p in pages_to_dump:
    print(f"==================== PAGE {p} ====================")
    print(doc[p-1].get_text())
