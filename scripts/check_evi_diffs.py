with open('submissions/sub_day2_high_precision.md') as f2, open('submissions/sub_day3_high_precision.md') as f3:
    t2 = f2.read()
    t3 = f3.read()

import re
p = re.compile(r'^##\s+([a-f0-9\-]+)', re.MULTILINE)
m2 = [m.group(1) for m in p.finditer(t2)]

sec2 = {}
for qid in m2:
    start = t2.find(f'## {qid}')
    end = t2.find('\n## ', start + 1)
    sec2[qid] = t2[start:end].strip() if end != -1 else t2[start:].strip()

sec3 = {}
for qid in m2:
    start = t3.find(f'## {qid}')
    end = t3.find('\n## ', start + 1)
    sec3[qid] = t3[start:end].strip() if end != -1 else t3[start:].strip()

import pandas as pd
df = pd.read_csv('Test.csv')
qid_to_case = df.set_index('ID')['Case_ID'].to_dict()

# Print questions where answer is SAME but evidence is DIFFERENT
same_ans_diff_evi = []
for qid in m2:
    s2 = sec2[qid]
    s3 = sec3[qid]
    p2 = s2.split('### Evidence')
    p3 = s3.split('### Evidence')
    ans2 = p2[0].replace(f'## {qid}', '').strip()
    ans3 = p3[0].replace(f'## {qid}', '').strip()
    evi2 = p2[1].strip() if len(p2) > 1 else ""
    evi3 = p3[1].strip() if len(p3) > 1 else ""
    if ans2 == ans3 and evi2 != evi3:
        same_ans_diff_evi.append((qid, qid_to_case[qid], evi2, evi3))

print(f"Total questions with same answer but different evidence: {len(same_ans_diff_evi)}")
for qid, cid, e2, e3 in same_ans_diff_evi[:5]:
    print(f"[{qid}] Case: {cid}")
    print(f"  Day 2 Evidence:\n{e2}")
    print(f"  Day 3 Evidence:\n{e3}")
    print("=" * 50)
