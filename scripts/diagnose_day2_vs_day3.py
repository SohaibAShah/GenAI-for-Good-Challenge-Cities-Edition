import re
import pandas as pd

with open('submissions/sub_day2_high_precision.md') as f2, open('submissions/sub_day3_high_precision.md') as f3:
    t2 = f2.read()
    t3 = f3.read()

p = re.compile(r'^##\s+([a-f0-9\-]+)', re.MULTILINE)
m2 = [m.group(1) for m in p.finditer(t2)]

sec2 = {}
for i, qid in enumerate(m2):
    start = t2.find(f'## {qid}')
    end = t2.find('\n## ', start + 1)
    sec2[qid] = t2[start:end].strip() if end != -1 else t2[start:].strip()

sec3 = {}
for i, qid in enumerate(m2):
    start = t3.find(f'## {qid}')
    end = t3.find('\n## ', start + 1)
    sec3[qid] = t3[start:end].strip() if end != -1 else t3[start:].strip()

df = pd.read_csv('Test.csv')
qid_to_case = df.set_index('ID')['Case_ID'].to_dict()
qid_to_domain = df.set_index('ID')['Domain'].to_dict()
qid_to_q = df.set_index('ID')['Question'].to_dict()

ans_diff = []
evi_diff = []

for qid in m2:
    s2 = sec2[qid]
    s3 = sec3[qid]
    
    parts2 = s2.split('### Evidence')
    ans2 = parts2[0].replace(f'## {qid}', '').strip()
    evi2 = parts2[1].strip() if len(parts2) > 1 else ""
    
    parts3 = s3.split('### Evidence')
    ans3 = parts3[0].replace(f'## {qid}', '').strip()
    evi3 = parts3[1].strip() if len(parts3) > 1 else ""
    
    if ans2 != ans3:
        ans_diff.append((qid, qid_to_case[qid], qid_to_domain[qid], ans2, ans3))
    if evi2 != evi3:
        evi_diff.append((qid, qid_to_case[qid], qid_to_domain[qid], evi2, evi3))

print(f"Total questions with different ANSWERS: {len(ans_diff)}")
print(f"Total questions with different EVIDENCE: {len(evi_diff)}")

print("\nBreakdown of Answer Differences by Case:")
cases_diff = pd.Series([x[1] for x in ans_diff]).value_counts()
print(cases_diff)

print("\nSample of Answer Differences:")
for qid, cid, dom, a2, a3 in ans_diff[:10]:
    print(f"[{qid}] Case: {cid} ({dom})")
    print(f"  Q: {qid_to_q[qid][:100]}")
    print(f"  Day 2: {a2}")
    print(f"  Day 3: {a3}")
    print("-" * 50)
