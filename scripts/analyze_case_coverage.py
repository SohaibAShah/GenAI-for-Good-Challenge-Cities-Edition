import sys
sys.path.insert(0, ".")
import pandas as pd
import json

df = pd.read_csv('Test.csv')
from src.tools.orchestrator import ToolOrchestrator

orch = ToolOrchestrator()

# Let's check Day 2 vs Day 3 solvers
# In Day 2, orchestrator had 159 Qs. In Day 3, it had 215 Qs.
solved_qids = []
for idx, row in df.iterrows():
    qid = str(row['ID']).strip()
    q = row['Question']
    ctx = row['Context'] if pd.notna(row['Context']) else ""
    sids = json.loads(row['Source_IDs']) if pd.notna(row['Source_IDs']) else []
    sol = orch.solve(qid, q, ctx, sids)
    if sol and sol.get('answer'):
        solved_qids.append(qid)

print(f"Total solved QIDs in Day 3 Orchestrator: {len(solved_qids)}")

# Group by Domain and Case_ID
df['is_solved'] = df['ID'].isin(solved_qids)

for domain in ['transport', 'urban_greenery', 'buildings_energy']:
    sub = df[df['Domain'] == domain]
    cases = sub.groupby('Case_ID').agg(
        total_q=('ID', 'count'),
        solved_q=('is_solved', 'sum')
    )
    fully_solved = (cases['solved_q'] == cases['total_q']).sum()
    partially_solved = ((cases['solved_q'] > 0) & (cases['solved_q'] < cases['total_q'])).sum()
    unsolved = (cases['solved_q'] == 0).sum()
    total_cases = len(cases)
    
    # Calculate coverage of cases
    case_coverage = (cases['solved_q'] / cases['total_q']).mean() * 100
    
    print(f"\nDomain: {domain} ({total_cases} cases, {len(sub)} questions)")
    print(f"  Fully solved cases    : {fully_solved} / {total_cases}")
    print(f"  Partially solved cases: {partially_solved} / {total_cases}")
    print(f"  Unsolved cases        : {unsolved} / {total_cases}")
    print(f"  Question solved share : {cases['solved_q'].sum()} / {cases['total_q'].sum()} ({cases['solved_q'].sum()/cases['total_q'].sum()*100:.1f}%)")
    print(f"  Mean case solved share: {case_coverage:.1f}%")
