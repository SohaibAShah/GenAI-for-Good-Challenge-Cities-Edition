import pandas as pd
import json

df = pd.read_csv('Test.csv')
sm = pd.read_csv('SourceManifest.csv')
sids_to_files = dict(zip(sm['Source_ID'], sm['File']))

cases = [
    'roof-and-modelling',
    '3633bca5-bcc8-4252-b071-993dc3dcb7fd',
    '4defb7fa-ade8-42cb-8388-157b05fb735a',
    'b73c4628-d558-4232-ab45-18992df29c70',
    'c9cf3f62-e562-4130-8335-46767d176646',
    'f1872566-4922-49e3-8ffe-a683b72bfdcd',
    'edb0c308-25a6-4c2c-a3bf-22a0c38359bb',
    '2d72a55e-622f-4fe2-9a4d-8d460e05ba97',
    'e25b75d6-3ba6-414d-bc03-38a5e128a019',
    '0aca42d2-868a-44a2-b6f8-7779ddab886f',
    '3d06119d-bee5-451d-9d51-c8b05ad5ce03',
    '73089352-2bae-4c81-b856-ca29222e8df8'
]

for cid in cases:
    grp = df[df['Case_ID'] == cid]
    print("="*60)
    print(f"CASE: {cid} ({len(grp)} Qs)")
    for _, r in grp.iterrows():
        sids = json.loads(r['Source_IDs']) if pd.notna(r['Source_IDs']) else []
        files = [sids_to_files.get(s, s) for s in sids]
        print(f"  ID: {r['ID']}")
        print(f"  Q: {r['Question']}")
        print(f"  Files: {files}")
