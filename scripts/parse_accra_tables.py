import re

with open("sources/SRC_1613187ceffd__accra.html", "r", encoding="utf-8", errors="ignore") as f:
    html = f.read()

# Let's extract Table 2, Table 3, Table 4, Table 5, Table 6, Table 7, Table 8
tables = re.findall(r"(<table[^>]*>.*?</table>)", html, re.DOTALL)
print(f"Found {len(tables)} tables")

for i, t in enumerate(tables):
    # strip tags for preview
    t_clean = re.sub(r"<[^>]+>", " ", t)
    t_clean = " ".join(t_clean.split())
    print(f"\n--- TABLE {i+1} ---")
    print(t_clean[:300])

# Also search for interview dates in methods section
m = re.search(r"household.*interview|data collection|survey was conducted", html, re.IGNORECASE)
if m:
    start = max(0, m.start() - 200)
    end = min(len(html), m.end() + 500)
    print("\n--- SURVEY TIMING ---")
    print(re.sub(r"<[^>]+>", " ", html[start:end]))
