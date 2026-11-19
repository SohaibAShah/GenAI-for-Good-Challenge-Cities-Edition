import pandas as pd
import json

df = pd.read_csv("Test.csv")
manifest = pd.read_csv("SourceManifest.csv", keep_default_na=False)
sources_by_id = manifest.set_index("Source_ID").to_dict("index")

cases_to_inspect = [
    'durban-energy-trends',
    'esplanades-units-and-levels',
    '48c86e06-7458-494b-8ded-8885ac660a37',
    '680ac4ff-b399-49ec-8f79-2fff6dc64af8',
    '7c94e265-ba16-4ce3-9bc8-b1d367918ace',
    '2baaf3b9-6b10-4c33-8bcd-841002597ba4',
    'c41f5406-af9c-434d-a831-275756218c94',
    '30aee590-3019-4ca5-9081-645d65efde22'
]

for c in cases_to_inspect:
    sub = df[df['Case_ID'] == c]
    print(f"\n=======================================================")
    print(f"CASE: {c} ({len(sub)} questions, Domain: {sub['Domain'].iloc[0]})")
    sids_raw = sub['Source_IDs'].iloc[0]
    import ast
    try:
        sids = ast.literal_eval(sids_raw)
    except:
        sids = [s.strip() for s in sids_raw.split(';') if s.strip()]
    files = [sources_by_id.get(s, {}).get('Original_File', s) for s in sids]
    print(f"Files: {files}")
    for idx, r in sub.iterrows():
        print(f"  [{r['ID']}] Q: {r['Question']}")
