import pandas as pd
import json

manifest = pd.read_csv("SourceManifest.csv", keep_default_na=False)
sources_by_id = manifest.set_index("Source_ID").to_dict("index")
df_test = pd.read_csv("Test.csv")

def inspect_case(case_name):
    sub = df_test[df_test['Case_ID'] == case_name]
    print(f"\n=======================================================")
    print(f"CASE: {case_name} ({len(sub)} questions)")
    sids_raw = sub['Source_IDs'].iloc[0]
    import ast
    try:
        sids = ast.literal_eval(sids_raw)
    except:
        sids = [s.strip() for s in sids_raw.split(';') if s.strip()]
    for sid in sids:
        s_info = sources_by_id.get(sid, {})
        print(f"  SID: {sid} -> File: {s_info.get('File')} | Orig: {s_info.get('Original_File')}")

inspect_case("24511416-da0d-4929-a802-fd0165ccb014")
inspect_case("2d5687bc-5464-464a-b693-c85615337a92")
inspect_case("release-and-coverage")
inspect_case("service-reporting")
inspect_case("febc7017-f3d0-4e4c-afce-e9b4ae78fe57")
inspect_case("durban-energy-trends")
