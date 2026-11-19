import sys
sys.path.insert(0, '.')
import json
import pandas as pd
from src.tools.orchestrator import ToolOrchestrator

test_df = pd.read_csv('Test.csv')
orch = ToolOrchestrator()

solved = 0
by_case = {}
for idx, r in test_df.iterrows():
    sids = json.loads(r['Source_IDs'])
    res = orch.solve(r['ID'], r['Question'], r['Context'], sids)
    cid = r['Case_ID']
    if cid not in by_case:
        by_case[cid] = {'total': 0, 'solved': 0, 'domain': r['Domain']}
    by_case[cid]['total'] += 1
    if res:
        solved += 1
        by_case[cid]['solved'] += 1

print(f"Total questions solved: {solved} / {len(test_df)} ({solved/len(test_df)*100:.2f}%)")
fully_solved_cases = [c for c, v in by_case.items() if v['solved'] == v['total']]
partial_cases = [c for c, v in by_case.items() if 0 < v['solved'] < v['total']]
print(f"Fully solved cases: {len(fully_solved_cases)} / {len(by_case)}")
print(f"Partial cases: {len(partial_cases)} / {len(by_case)}")

print("\nPartial Cases Details:")
for c in partial_cases:
    v = by_case[c]
    print(f"\n--- {c} ({v['solved']}/{v['total']}) [{v['domain']}] ---")
    sub_df = test_df[test_df['Case_ID'] == c]
    for idx, r in sub_df.iterrows():
        sids = json.loads(r['Source_IDs'])
        res = orch.solve(r['ID'], r['Question'], r['Context'], sids)
        status = "SOLVED" if res else "MISSING"
        print(f"  [{status}] {r['ID']}: {r['Question'][:75]}...")

domain_stats = {}
for cid, v in by_case.items():
    d = v['domain']
    if d not in domain_stats:
        domain_stats[d] = {'cases_total': 0, 'cases_full': 0, 'qs_total': 0, 'qs_solved': 0}
    domain_stats[d]['cases_total'] += 1
    if v['solved'] == v['total']:
        domain_stats[d]['cases_full'] += 1
    domain_stats[d]['qs_total'] += v['total']
    domain_stats[d]['qs_solved'] += v['solved']

for d, s in domain_stats.items():
    cf = s['cases_full']
    ct = s['cases_total']
    qs = s['qs_solved']
    qt = s['qs_total']
    print(f"Domain: {d:<18} -> Full Cases: {cf:2d}/{ct:2d} ({cf/ct*100:5.1f}%), Qs: {qs:3d}/{qt:3d} ({qs/qt*100:5.1f}%)")
