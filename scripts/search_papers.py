import re

def search_html(fname, keywords):
    print(f"\n--- Searching {fname} ---")
    try:
        with open(fname, "r", encoding="utf-8") as f:
            content = f.read()
        # strip html tags
        clean_text = re.sub(r'<[^>]+>', ' ', content)
        clean_text = re.sub(r'\s+', ' ', clean_text)
        
        for m in re.finditer(r'([^.]{0,100}(' + '|'.join(keywords) + r')[^.]{0,200}\.)', clean_text, re.IGNORECASE):
            print(f"  {m.group(1).strip()}\n")
    except Exception as e:
        print(f"Error {fname}: {e}")

search_html("sources/SRC_f1eb6591088a__kenya.html", ["Garissa", "Wajir", "Mandera", "Scenario 7", "scenario-7"])
search_html("sources/SRC_c0d5c6198792__burgos.html", ["68.91", "73.33", "shelter", "fieldwork", "unidentified", "accessible"])
search_html("sources/SRC_1613187ceffd__accra.html", ["physical health", "150 metres", "children to play", "improved"])

