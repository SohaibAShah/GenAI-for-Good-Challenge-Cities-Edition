from pathlib import Path
import unicodedata

for day in [1, 2, 3, 4, 5, 6]:
    p = Path(f"submissions/sub_day{day}_high_precision.md")
    if not p.exists():
        continue
    text = p.read_text(encoding="utf-8")
    non_ascii = {ch for ch in text if ord(ch) > 127}
    print(f"\n--- Day {day} ({len(non_ascii)} non-ascii chars) ---")
    for ch in sorted(non_ascii):
        print(f"  {ch!r} (U+{ord(ch):04X}): {unicodedata.name(ch, 'UNKNOWN')}")
