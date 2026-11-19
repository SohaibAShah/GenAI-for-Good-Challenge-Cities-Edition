import re

with open("sources/SRC_1613187ceffd__accra.html", "r", encoding="utf-8") as f:
    html = f.read()

# find Table 4 HTML
pos = html.find("Table 4")
if pos != -1:
    print(html[pos:pos+4000])
