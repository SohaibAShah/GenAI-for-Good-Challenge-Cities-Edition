#!/usr/bin/env python3
import json
from pathlib import Path
from collections import defaultdict
import pandas as pd

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
test_df = pd.read_csv(PROJECT_ROOT / "data/raw/Test.csv")
manifest = pd.read_csv(PROJECT_ROOT / "data/raw/SourceManifest.csv")
src_by_id = manifest.set_index("Source_ID").to_dict("index")

cases = defaultdict(list)
for idx, row in test_df.iterrows():
    cases[row["Case_ID"]].append(row)

print(f"Total Unique Cases in Test.csv: {len(cases)}")

catalog = []
for cid, rows in cases.items():
    domain = rows[0]["Domain"]
    num_q = len(rows)
    all_sids = set()
    for r in rows:
        all_sids.update(json.loads(r["Source_IDs"]))
    
    files = [src_by_id.get(s, {}).get("Original_File", s) for s in all_sids]
    exts = list(set(Path(f).suffix.lower() for f in files))
    
    catalog.append({
        "Case_ID": cid,
        "Domain": domain,
        "Num_Questions": num_q,
        "Extensions": exts,
        "Files": files,
        "Sample_Question": rows[0]["Question"][:100],
        "Sample_Context": rows[0]["Context"][:100]
    })

cat_df = pd.DataFrame(catalog).sort_values(by="Num_Questions", ascending=False)
cat_df.to_csv(PROJECT_ROOT / "logs/cases_catalog.csv", index=False)
print("Saved cases catalog to logs/cases_catalog.csv")
print(cat_df[["Case_ID", "Domain", "Num_Questions", "Extensions"]].head(25))
