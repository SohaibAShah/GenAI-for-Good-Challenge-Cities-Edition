import pandas as pd
from collections import defaultdict

df_test = pd.read_csv("Test.csv")
manifest = pd.read_csv("SourceManifest.csv", keep_default_na=False)
sources_by_id = manifest.set_index("Source_ID").to_dict("index")

case_groups = defaultdict(list)
for idx, row in df_test.iterrows():
    case_groups[row['Case_ID']].append(row)

print(f"Total Cases: {len(case_groups)}")
# Sort by number of questions descending
sorted_cases = sorted(case_groups.items(), key=lambda x: len(x[1]), reverse=True)

with open("scripts/case_inventory.txt", "w", encoding="utf-8") as out:
    for case_id, rows in sorted_cases:
        domain = rows[0]['Domain']
        sids = str(rows[0]['Source_IDs']).split(';')
        files = [sources_by_id.get(s.strip(), {}).get('Original_File', s.strip()) for s in sids if s.strip()]
        out.write(f"================================================================================\n")
        out.write(f"CASE: {case_id} ({len(rows)} questions, Domain: {domain})\n")
        out.write(f"Files: {files}\n")
        out.write(f"Source IDs: {sids}\n")
        out.write(f"--------------------------------------------------------------------------------\n")
        for r in rows:
            out.write(f"[{r['ID']}] Q: {r['Question']}\n")
            out.write(f"Context: {r['Context'][:150]}...\n\n")

print("Wrote detailed case inventory to scripts/case_inventory.txt")
