from pathlib import Path
import re
import pandas as pd

d6_text = Path("submissions/sub_day6_high_precision.md").read_text(encoding="utf-8")
manifest = pd.read_csv("SourceManifest.csv", keep_default_na=False)
valid_sids = set(manifest["Source_ID"])

pattern = re.compile(r"^##\s+([a-f0-9\-]+)\n\n(.*?)\n\n### Evidence\n(.*?)(?=\n## |\Z)", re.DOTALL | re.MULTILINE)
matches = list(pattern.finditer(d6_text))

unknown_sids = []
pipe_issues = []
newline_in_ev = []

for m in matches:
    qid = m.group(1).strip()
    ev_block = m.group(3).strip()
    for l in ev_block.splitlines():
        l_str = l.strip()
        if not l_str:
            continue
        if not l_str.startswith("- "):
            pipe_issues.append((qid, "no bullet prefix", l_str))
            continue
        content = l_str[2:]
        parts = [p.strip() for p in content.split("|")]
        if len(parts) != 3:
            pipe_issues.append((qid, f"parts count={len(parts)}", l_str))
            continue
        sid = parts[0]
        # Check if sid is valid or if there are multiple sids or weird prefixes
        if sid not in valid_sids and sid != "SRC_UNKNOWN":
            unknown_sids.append((qid, sid, l_str))

print(f"Total pipe issues: {len(pipe_issues)}")
for err in pipe_issues[:10]:
    print(" ", err)

print(f"Total unknown SIDs: {len(unknown_sids)}")
for err in unknown_sids[:20]:
    print(" ", err)
