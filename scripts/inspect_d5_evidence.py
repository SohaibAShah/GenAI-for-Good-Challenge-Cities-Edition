from pathlib import Path
import re
import pandas as pd

d5_text = Path("submissions/sub_day5_high_precision.md").read_text(encoding="utf-8")
manifest = pd.read_csv("SourceManifest.csv", keep_default_na=False)
valid_sids = set(manifest["Source_ID"])

pattern = re.compile(r"^##\s+([a-f0-9\-]+)\n\n(.*?)\n\n### Evidence\n(.*?)(?=\n## |\Z)", re.DOTALL | re.MULTILINE)
matches = list(pattern.finditer(d5_text))

unknown_sids = []
for m in matches:
    qid = m.group(1).strip()
    ev_block = m.group(3).strip()
    for l in ev_block.splitlines():
        l_str = l.strip()
        if not l_str.startswith("- "):
            continue
        content = l_str[2:]
        parts = [p.strip() for p in content.split("|")]
        if len(parts) == 3:
            sid = parts[0]
            if sid not in valid_sids and sid != "SRC_UNKNOWN":
                unknown_sids.append((qid, sid, l_str))

print(f"Total unknown SIDs in D5: {len(unknown_sids)}")
for err in unknown_sids[:20]:
    print(" ", err)
