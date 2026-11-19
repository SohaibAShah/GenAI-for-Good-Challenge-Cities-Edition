import re
import unicodedata
from pathlib import Path
import pandas as pd

d5_path = Path("submissions/sub_day5_high_precision.md")
d6_path = Path("submissions/sub_day6_high_precision.md")
test_path = Path("Test.csv")

d5_text = d5_path.read_text(encoding="utf-8")
d6_text = d6_path.read_text(encoding="utf-8")
test_df = pd.read_csv(test_path)
expected_ids = list(test_df["ID"])

print("D5 size:", len(d5_text.encode("utf-8")), "bytes")
print("D6 size:", len(d6_text.encode("utf-8")), "bytes")

d5_ids = re.findall(r"^##\s+([a-f0-9\-]+)", d5_text, re.MULTILINE)
d6_ids = re.findall(r"^##\s+([a-f0-9\-]+)", d6_text, re.MULTILINE)

print("D5 test IDs:", len(d5_ids))
print("D6 test IDs:", len(d6_ids))
print("Expected test IDs:", len(expected_ids))
print("D6 matches expected IDs in exact order:", d6_ids == expected_ids)

# Check evidence headers
d5_ev = re.findall(r"^### Evidence", d5_text, re.MULTILINE)
d6_ev = re.findall(r"^### Evidence", d6_text, re.MULTILINE)
print("D5 Evidence count:", len(d5_ev))
print("D6 Evidence count:", len(d6_ev))

# Check sections in D6: does every section have exactly one answer paragraph and valid evidence bullets?
pattern = re.compile(r"^##\s+([a-f0-9\-]+)\n\n(.*?)\n\n### Evidence\n(.*?)(?=\n## |\Z)", re.DOTALL | re.MULTILINE)
matches_d6 = list(pattern.finditer(d6_text))
print("D6 matched sections with exact regex:", len(matches_d6))

matches_d5 = list(pattern.finditer(d5_text))
print("D5 matched sections with exact regex:", len(matches_d5))

if len(matches_d6) != 600:
    print("WARNING: Some sections did not match the expected structure in D6!")
    # Find which sections didn't match
    matched_qids = {m.group(1).strip() for m in matches_d6}
    missing = [qid for qid in expected_ids if qid not in matched_qids]
    print(f"Non-matching QIDs ({len(missing)}):", missing[:10])

# Inspect evidence bullets format in D6
bullet_errors = []
for m in matches_d6:
    qid = m.group(1).strip()
    ev_block = m.group(3).strip()
    lines = [l.strip() for l in ev_block.splitlines() if l.strip()]
    if not (1 <= len(lines) <= 2):
        bullet_errors.append((qid, f"Invalid bullet count: {len(lines)}"))
    for l in lines:
        if not l.startswith("- "):
            bullet_errors.append((qid, f"Bullet doesn't start with '- ': {l}"))
        parts = l[2:].split("|")
        if len(parts) != 3:
            bullet_errors.append((qid, f"Bullet doesn't have 3 pipe-separated parts ({len(parts)}): {l}"))

print(f"Evidence bullet formatting issues in D6: {len(bullet_errors)}")
for err in bullet_errors[:10]:
    print(" ", err)
