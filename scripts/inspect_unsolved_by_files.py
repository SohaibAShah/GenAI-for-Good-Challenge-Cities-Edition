import pandas as pd
from pathlib import Path
from collections import defaultdict
from src.tools.orchestrator import ToolOrchestrator

import json

test = pd.read_csv("Test.csv")
manifest = pd.read_csv("SourceManifest.csv", keep_default_na=False).set_index("Source_ID")
orch = ToolOrchestrator()

def parse_sids(val):
    if not val or pd.isna(val): return []
    val = str(val).strip()
    if val.startswith("["):
        try:
            return json.loads(val.replace("'", '"'))
        except:
            pass
    return [s.strip(" '\"[]") for s in val.split(",") if s.strip(" '\"[]")]

unsolved_cases = {}
for case_id, group in test.groupby("Case_ID"):
    solved = True
    for _, row in group.iterrows():
        sids = parse_sids(row["Source_IDs"])
        qid = row["ID"] if "ID" in row else row.get("Test_ID", "")
        res = orch.solve(qid, row["Question"], row["Context"], sids)
        if not res:
            solved = False
            break
    if not solved:
        sids = parse_sids(group.iloc[0]["Source_IDs"])
        files = [manifest.loc[s]["Original_File"] if s in manifest.index else s for s in sids]
        domain = group.iloc[0]["Domain"]
        unsolved_cases[case_id] = {"domain": domain, "n_q": len(group), "files": files}

file_groups = defaultdict(list)
for cid, info in unsolved_cases.items():
    file_key = tuple(sorted(info["files"]))
    file_groups[file_key].append((cid, info["domain"], info["n_q"]))

print(f"Total unsolved cases: {len(unsolved_cases)}")
for fkey, cases in sorted(file_groups.items(), key=lambda x: -sum(c[2] for c in x[1])):
    tot_qs = sum(c[2] for c in cases)
    print(f"\n--- Files: {fkey} (Total cases: {len(cases)}, Total Qs: {tot_qs}) ---")
    for cid, domain, nq in cases:
        print(f"  [{domain}] {cid} ({nq} Qs)")
