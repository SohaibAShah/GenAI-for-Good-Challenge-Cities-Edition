with open("sources/SRC_6bc0da1d4d44__Analysis.md") as f:
    text = f.read()

print("=== Analysis.md for Tombstone ===")
lines = text.split("\n")
for i, l in enumerate(lines):
    if any(k in l.lower() for k in ["tombstone", "fire eng", "sanborn", "brewery", "cabin", "huachuca", "cart", "hose", "pipe", "freemont", "fremont"]):
        print(f"L{i}:", "\n  ".join(lines[max(0, i-2):min(len(lines), i+6)]))
