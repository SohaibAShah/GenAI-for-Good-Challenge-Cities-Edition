with open("submissions/sub_day2_high_precision_raw.md") as f:
    text = f.read()

import re

tombstone_qids = [
    "0f22c57c-6c9e-4237-b4d1-e72411f4bdc7",
    "117d1775-5e21-4216-be9f-93051de19297",
    "4f9660d7-f3d2-4c7b-8f29-dcacafd1ca95",
    "6ccf53c8-5cb9-44c0-b94c-8e1462c1a0c9",
    "96b19d08-10d6-405c-8ff5-de30bf6d6aff",
    "c1c9e15a-af5b-4305-8df0-86bf5af010a1",
    "cd37a3a8-824a-4e72-8d72-7c329b68a6e6"
]

print("=== DAY 2 RAW ANSWERS FOR TOMBSTONE ===")
for qid in tombstone_qids:
    m = re.search(r"## " + qid + r"\n\n(.*?)\n\n### Evidence\n(.*?)(?=\n## |\Z)", text, re.DOTALL)
    if m:
        ans, ev = m.groups()
        print(f"\n--- {qid} ---")
        print("Answer:", ans.strip())
        print("Evidence:", ev.strip())
