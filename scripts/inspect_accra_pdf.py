import fitz  # PyMuPDF
import re

doc = fitz.open("sources/SRC_f2859e17ab7b__accra.pdf")
print("Total pages in accra.pdf:", len(doc))

# Search for specific queries across all pages
for page_num in range(len(doc)):
    text = doc[page_num].get_text()
    
    # 1. Check Table 2
    if "Table 2" in text and "Sociodemographic" in text:
        print(f"\n================ PAGE {page_num + 1}: TABLE 2 ================")
        print(text)
        
    # 2. Check survey dates / interview dates
    if any(k in text.lower() for k in ["interview", "data collection", "december", "january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november"]) and "survey" in text.lower() and page_num < 5:
        # Look for date ranges in methods
        m = re.findall(r"(?:between|from|in)\s+(?:january|february|march|april|may|june|july|august|september|october|november|december)\s+\d{4}", text, re.IGNORECASE)
        if m:
            print(f"\n--- Page {page_num + 1} Survey dates: {m} ---")
            lines = [l for l in text.split("\n") if any(x in l.lower() for x in ["conducted", "interview", "survey", "questionnaire"])]
            print("\n".join(lines[:10]))
