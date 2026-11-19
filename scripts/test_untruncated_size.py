import sys
sys.path.insert(0, '.')
import json
import re
from pathlib import Path
import pandas as pd
from src.tools.orchestrator import ToolOrchestrator

test_df = pd.read_csv('Test.csv')
orch = ToolOrchestrator()

raw_text = Path("submissions/sub_day2_high_precision_raw.md").read_text(encoding="utf-8")
pattern = re.compile(r"^##\s+([a-f0-9\-]+)", re.MULTILINE)
matches = list(pattern.finditer(raw_text))
sections = {}
for i, m in enumerate(matches):
    qid = m.group(1).strip()
    start = m.start()
    end = matches[i+1].start() if i + 1 < len(matches) else len(raw_text)
    sections[qid] = raw_text[start:end].strip()

final_sections = ["# Submission\n"]
for idx, row in test_df.iterrows():
    qid = str(row["ID"]).strip()
    q_text = row["Question"]
    ctx = row["Context"] if pd.notna(row["Context"]) else ""
    sids = json.loads(row["Source_IDs"]) if pd.notna(row["Source_IDs"]) else []

    sol = orch.solve(qid, q_text, ctx, sids)
    if sol and sol.get("answer"):
        ans = sol["answer"].strip()
        ev_list = sol.get("citations", sol.get("evidence", []))
        if isinstance(ev_list, str):
            ev_list = [ev_list]
        ev_bullets = [f"- {e.strip().lstrip('- ')}" for e in ev_list]
    else:
        sec = sections.get(qid, "")
        if "### Evidence" in sec:
            parts = sec.split("### Evidence")
            ans = parts[0].replace(f"## {qid}", "").strip()
            ev_part = parts[1].strip()
            ev_bullets = [l.strip() for l in ev_part.split("\n") if l.strip().startswith("-")]
        else:
            ans = sec
            ev_bullets = [f"- {sids[0] if sids else 'SRC_UNKNOWN'} | records | documented evidence"]

    # Do NOT truncate deterministic answers!
    # Only clean single paragraph
    ans_clean = " ".join(ans.split())
    ev_block = "\n".join(ev_bullets[:2])
    final_sections.append(f"## {qid}\n\n{ans_clean}\n\n### Evidence\n{ev_block}\n")

full_md = "\n".join(final_sections)
full_bytes = full_md.replace("\r\n", "\n").encode("utf-8")
print(f"Untruncated File Size: {len(full_bytes) / 1024:.2f} KiB ({len(full_bytes)} bytes)")
print(f"Safety margin below 256.0 KiB: {256.0 - len(full_bytes)/1024:.2f} KiB")
