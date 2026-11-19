import sys
sys.path.insert(0, ".")
import re, json, pandas as pd
from src.tools.orchestrator import ToolOrchestrator
from src.tools.evidence_formatter import format_evidence_bullet

orch = ToolOrchestrator()
test_df = pd.read_csv("Test.csv")

with open("submissions/sub_day2_high_precision_raw.md", "r", encoding="utf-8") as f:
    raw_text = f.read()

sections = {}
for match in re.finditer(r"##\s+([a-f0-9\-]+)\n\n(.*?)(?=\n## |\Z)", raw_text, re.DOTALL):
    sections[match.group(1).strip()] = match.group(2).strip()

final_sections = ["# Submission\n"]
truncated_count = 0

for idx, row in test_df.iterrows():
    qid = str(row["ID"]).strip()
    sol = orch.solve(qid, row["Question"], row["Context"], json.loads(row["Source_IDs"]))
    if sol and sol.get("answer"):
        ans_clean = " ".join(sol["answer"].split())
        ev_list = sol.get("evidence", sol.get("citations", []))
        if isinstance(ev_list, str):
            ev_list = [ev_list]
        formatted_bullets = [format_evidence_bullet(ev_list[0])]
    else:
        sec = sections.get(qid, "")
        if "### Evidence" in sec:
            parts = sec.split("### Evidence")
            ans_part = parts[0]
            ev_part = parts[1].strip()
        else:
            ans_part = sec
            ev_part = "- SRC_UNKNOWN | records | documented evidence"
        ans_clean = " ".join(re.sub(r"^##\s+[^\n]+", "", ans_part).split())
        ans_clean = re.sub(r"^[\-\*\•\d\.\)]+\s*", "", ans_clean).strip()
        if len(ans_clean) > 150:
            cut = ans_clean[:145].rfind(".")
            if cut > 60:
                ans_clean = ans_clean[:cut+1]
            else:
                ans_clean = ans_clean[:140].rsplit(" ", 1)[0] + "."
        first_bullet = ev_part.split("\n")[0].strip()
        formatted_bullets = [format_evidence_bullet(first_bullet)]
        
    ans_clean = ans_clean.replace("«", '"').replace("»", '"').replace("α", "alpha")
    ev_block = formatted_bullets[0]
    section = f"## {qid}\n\n{ans_clean}\n\n### Evidence\n{ev_block}\n"
    final_sections.append(section)

full_content = "\n".join(final_sections)
content_bytes = full_content.encode("utf-8")
print(f"Total size: {len(content_bytes) / 1024:.2f} KiB ({len(content_bytes)} bytes)")
print("Max file size limit: 256.0 KiB (262,144 bytes)")
print(f"Safety buffer: {(262144 - len(content_bytes)) / 1024:.2f} KiB")
