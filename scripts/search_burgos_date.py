import re

with open("sources/SRC_c0d5c6198792__burgos.html", "r", encoding="utf-8") as f:
    html = f.read()

clean = re.sub(r'<[^>]+>', ' ', html)
clean = re.sub(r'\s+', ' ', clean)

for m in re.finditer(r'([^.]{0,100}(fieldwork|conducted|between|survey|months|202)[^.]{0,200}\.)', clean, re.IGNORECASE):
    print(m.group(1).strip() + "\n")
