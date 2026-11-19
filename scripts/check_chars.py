from pathlib import Path
import unicodedata

d5_text = Path("submissions/sub_day5_high_precision.md").read_text(encoding="utf-8")
d6_text = Path("submissions/sub_day6_high_precision.md").read_text(encoding="utf-8")

d5_chars = set(d5_text)
d6_chars = set(d6_text)

new_chars = d6_chars - d5_chars
print("Characters in D6 that were NOT in D5:")
for ch in sorted(new_chars):
    print(f"  {ch!r} (ord {ord(ch)}, hex {hex(ord(ch))}): {unicodedata.name(ch, 'UNKNOWN')}")
