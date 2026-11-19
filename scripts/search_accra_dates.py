import fitz
import re

doc = fitz.open("sources/SRC_f2859e17ab7b__accra.pdf")
print("Searching for interview dates...")

for page_num in range(len(doc)):
    text = doc[page_num].get_text()
    for line in text.split("\n"):
        if any(w in line.lower() for w in ["conducted", "interview", "questionnaire", "data collection", "survey"]):
            if any(y in line for y in ["201", "202", "month", "january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]):
                print(f"P.{page_num+1}: {line}")
        # also search for S1 File or supplementary
        if "s1 table" in line.lower() or "s1 file" in line.lower():
            print(f"P.{page_num+1} supp: {line}")
