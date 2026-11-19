import sys
sys.path.insert(0, '.')
import pandas as pd
import json
from src.tools.orchestrator import ToolOrchestrator

test_df = pd.read_csv('Test.csv')
orch = ToolOrchestrator()

manifest = pd.read_csv('SourceManifest.csv').set_index('Source_ID')

domain_cases = {}
domain_solved_cases = {}
domain_qs = {}
domain_solved_qs = {}

case_status = {}

for cid, group in test_df.groupby('Case_ID'):
    dom = group.iloc[0]['Domain']
    total_q = len(group)
    solved_q = 0
    for _, row in group.iterrows():
        qid = str(row['ID']).strip()
        q = row['Question']
        ctx = row['Context'] if pd.notna(row['Context']) else ''
        sids = json.loads(row['Source_IDs']) if pd.notna(row['Source_IDs']) else []
        sol = orch.solve(qid, q, ctx, sids)
        if sol and sol.get('answer'):
            solved_q += 1
            
    is_full = (solved_q == total_q)
    case_status[cid] = {
        'domain': dom,
        'total': total_q,
        'solved': solved_q,
        'is_full': is_full,
        'sources': list(set([s for sids in group['Source_IDs'].dropna() for s in json.loads(sids)]))
    }
    
    domain_cases[dom] = domain_cases.get(dom, 0) + 1
    domain_qs[dom] = domain_qs.get(dom, 0) + total_q
    if is_full:
        domain_solved_cases[dom] = domain_solved_cases.get(dom, 0) + 1
    domain_solved_qs[dom] = domain_solved_qs.get(dom, 0) + solved_q

print("=== DOMAIN COVERAGE ===")
theoretical_scores = []
for dom in sorted(domain_cases.keys()):
    c_tot = domain_cases[dom]
    c_sol = domain_solved_cases.get(dom, 0)
    q_tot = domain_qs[dom]
    q_sol = domain_solved_qs.get(dom, 0)
    case_pct = (c_sol / c_tot) * 100
    q_pct = (q_sol / q_tot) * 100
    # Assuming solved cases get 1.0, and unsolved cases get Day 1 baseline (~0.044)
    dom_theoretical = (c_sol * 1.0 + (c_tot - c_sol) * 0.044) / c_tot
    theoretical_scores.append(dom_theoretical)
    print(f"{dom:20s}: Cases {c_sol:2d}/{c_tot:2d} ({case_pct:5.1f}%) | Qs {q_sol:3d}/{q_tot:3d} ({q_pct:5.1f}%) | Est Dom Score: {dom_theoretical:.4f}")

total_theoretical = sum(theoretical_scores) / 3.0
print(f"\nOverall Theoretical Score (equal domain weighting): {total_theoretical:.4f}")

# Look at Buildings & Energy unsolved cases
print("\n=== BUILDINGS & ENERGY UNSOLVED CASES (40 CASES) ===")
be_unsolved = [cid for cid, st in case_status.items() if st['domain'] == 'buildings_energy' and not st['is_full']]
print(f"Total unsolved in buildings_energy: {len(be_unsolved)}")

# Group unsolved cases by source files
source_cases = {}
for cid in be_unsolved:
    sids = case_status[cid]['sources']
    files = tuple(sorted([str(manifest.loc[s, 'Original_File']) for s in sids if s in manifest.index]))
    source_cases.setdefault(files, []).append(cid)

for files, cids in sorted(source_cases.items(), key=lambda x: -len(x[1])):
    print(f"\nFiles: {files} -> {len(cids)} cases ({sum(case_status[c]['total'] for c in cids)} Qs)")
    for c in cids:
        print(f"  - {c} ({case_status[c]['total']} Qs)")
