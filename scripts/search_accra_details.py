import re

with open("sources/SRC_1613187ceffd__accra.html", "r", encoding="utf-8") as f:
    html = f.read()

clean = re.sub(r'<[^>]+>', ' ', html)
clean = re.sub(r'\s+', ' ', clean)

for m in re.finditer(r'([^.]{0,100}(sample size|respondents|household heads|users|surveyed|Table|physical health|children to play|distance)[^.]{0,250}\.)', clean, re.IGNORECASE):
    print(m.group(1).strip() + "\n")
