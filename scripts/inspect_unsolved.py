import pandas as pd
import json

test_df = pd.read_csv("Test.csv")
manifest_df = pd.read_csv("data/raw/SourceManifest.csv")
manifest_by_id = manifest_df.set_index("Source_ID")["File"].to_dict()

unsolved_cases = [
    "3633bca5-bcc8-4252-b071-993dc3dcb7fd", "b73c4628-d558-4232-ab45-18992df29c70",
    "e25b75d6-3ba6-414d-bc03-38a5e128a019", "c2a195aa-3292-4ec4-a9d9-62316c17fc6b",
    "c9cf3f62-e562-4130-8335-46767d176646", "edb0c308-25a6-4c2c-a3bf-22a0c38359bb",
    "022ce3aa-9c31-462f-8a23-285138f4a25e", "1cfaae85-4477-4f27-9756-352031299d17",
    "0230134a-6692-4816-acb9-7d1e6c92df94", "bf457b93-6f66-41c8-abbd-13347bc9403a",
    "6da27d4d-e23c-4323-affe-d6e07c2d608e", "0f39dd6d-b98a-40d2-aaf3-1ae5009544cc"
]

print(f"Analyzing {len(unsolved_cases)} unsolved cases:")
for cid in unsolved_cases:
    q_sub = test_df[test_df["Case_ID"] == cid]
    domain = q_sub["Domain"].iloc[0] if not q_sub.empty else "Unknown"
    all_sids = set()
    for sids_str in q_sub["Source_IDs"]:
        try:
            sids = json.loads(sids_str)
            all_sids.update(sids)
        except:
            pass
    files = [manifest_by_id.get(s, s) for s in all_sids]
    print(f"\n=== Case {cid} ({domain}, {len(q_sub)} Qs) ===")
    print(f"Context: {q_sub['Context'].iloc[0][:120] if not q_sub.empty else ''}")
    print(f"Files: {files}")
    for _, row in q_sub.iterrows():
        print(f"  [{row.ID}] {row.Question[:120]}")
