import re

with open("sources/SRC_1613187ceffd__accra.html", "r", encoding="utf-8", errors="ignore") as f:
    text = f.read()

# strip html tags simply
clean_text = re.sub(r"<[^>]+>", " ", text)
clean_text = " ".join(clean_text.split())

def search_text(pattern, context=200):
    for m in re.finditer(pattern, clean_text, re.IGNORECASE):
        start = max(0, m.start() - context)
        end = min(len(clean_text), m.end() + context)
        print(f"--- MATCH ({m.group(0)}) ---")
        print(clean_text[start:end].strip())
        print()

print("=== TABLE 2 / GENDER / SAMPLE ===")
search_text(r"1,914|1914|50\.4", 200)

print("\n=== INTERVIEW DATES / NDVI DATES ===")
search_text(r"interview|household survey|Landsat|cloud-free", 150)

print("\n=== 6.92 / ODDS RATIO / WOMEN ===")
search_text(r"6\.92|odds ratio", 150)

print("\n=== BAND 4 / BAND 5 / LANDSAT 7 ===")
search_text(r"band 4|band 5|Landsat 7", 150)

print("\n=== 83.8% / 33.6% ===")
search_text(r"83\.8|33\.6", 150)

print("\n=== HOME GREENING / HIGH INCOME ===")
search_text(r"high-income|home green", 150)
