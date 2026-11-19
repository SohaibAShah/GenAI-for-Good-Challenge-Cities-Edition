import re
from pathlib import Path

d5_text = Path("submissions/sub_day5_high_precision.md").read_text(encoding="utf-8")
d6_text = Path("submissions/sub_day6_high_precision.md").read_text(encoding="utf-8")

pattern = re.compile(r"^##\s+([a-f0-9\-]+)\n\n(.*?)\n\n### Evidence\n(.*?)(?=\n## |\Z)", re.DOTALL | re.MULTILINE)
d5_secs = {m.group(1).strip(): (m.group(2).strip(), m.group(3).strip()) for m in pattern.finditer(d5_text)}
d6_secs = {m.group(1).strip(): (m.group(2).strip(), m.group(3).strip()) for m in pattern.finditer(d6_text)}

diff_qids = []
for qid in d6_secs:
    if d5_secs.get(qid) != d6_secs.get(qid):
        diff_qids.append(qid)

print(f"Total sections differing between D5 and D6: {len(diff_qids)}")

# Check for any unusual characters, encoding issues, unescaped characters, or very long lines in the changed sections
for qid in diff_qids:
    ans, ev = d6_secs[qid]
    # Check if ans has newlines
    if "\n" in ans:
        print(f"QID {qid} ans has internal newline!")
    # Check if ev has weird format
    ev_lines = ev.splitlines()
    for l in ev_lines:
        if not l.startswith("- "):
            print(f"QID {qid} ev line doesn't start with '- ': {l}")
        parts = l[2:].split("|")
        if len(parts) != 3:
            print(f"QID {qid} ev line doesn't have 3 parts: {l}")
        # Check if any part is empty
        for idx, p in enumerate(parts):
            if not p.strip():
                print(f"QID {qid} ev part {idx} is empty: {l}")

print("Done checking structure of diffs.")
