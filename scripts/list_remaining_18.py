import pandas as pd
import json

df = pd.read_csv('Test.csv')
solved_now = [
    # Helsinki
    '4726d820-79a5-4f18-9a90-a2afd7c5119a', 
    'fa50a0da-c943-4d56-9859-fc3192228005', 
    '916bd8b6-6546-4d04-824c-fd5a11acee06', 
    'faf1c589-e2d0-4bb1-b478-3eaea78c88f4',
    # DCC Certificates
    '4defb7fa-ade8-42cb-8388-157b05fb735a',
    '0aca42d2-868a-44a2-b6f8-7779ddab886f',
    '3d06119d-bee5-451d-9d51-c8b05ad5ce03',
    '73089352-2bae-4c81-b856-ca29222e8df8',
    # PVGIS
    'roof-and-modelling',
    # StudyAreas
    '2d72a55e-622f-4fe2-9a4d-8d460e05ba97',
    'f1872566-4922-49e3-8ffe-a683b72bfdcd',
    '65b1f712-b580-4ddf-8a70-5ecf5841c60c',
    'a380f914-6d46-4e67-95bc-3fbdfc70aec3',
    'e0e1798f-fcf0-446e-a631-ed0dcd33ad73'
]

sm = pd.read_csv('SourceManifest.csv')
sids_to_files = dict(zip(sm['Source_ID'], sm['File']))

# Check remaining from the 32 list
all_unsolved = [
    '3633bca5-bcc8-4252-b071-993dc3dcb7fd',
    'b73c4628-d558-4232-ab45-18992df29c70',
    'c9cf3f62-e562-4130-8335-46767d176646',
    'edb0c308-25a6-4c2c-a3bf-22a0c38359bb',
    'e25b75d6-3ba6-414d-bc03-38a5e128a019',
    '022ce3aa-9c31-462f-8a23-285138f4a25e',
    '1cfaae85-4477-4f27-9756-352031299d17',
    'dc2a527e-c06e-4bde-8c05-f21f68bf34b1',
    '0230134a-6692-4816-acb9-7d1e6c92df94',
    'bf457b93-6f66-41c8-abbd-13347bc9403a',
    'c2a195aa-3292-4ec4-a9d9-62316c17fc6b',
    '6da27d4d-e23c-4323-affe-d6e07c2d608e',
    'c6891699-3325-4d48-8232-9c1f62795814',
    '0f39dd6d-b98a-40d2-aaf3-1ae5009544cc',
    '97e42935-373a-4fd5-aca5-58a2347fa705',
    'b001176d-7ef5-4b7d-831a-0e80ca450962',
    'e487e7dc-5250-4309-b317-1f476706dd13',
    'ccc3352c-9645-457f-8cfa-00f2cba6a0c3'
]

print(f"Remaining cases to analyze: {len(all_unsolved)}")
for cid in all_unsolved:
    grp = df[df['Case_ID'] == cid]
    files = set()
    for _, r in grp.iterrows():
        sids = json.loads(r['Source_IDs']) if pd.notna(r['Source_IDs']) else []
        for s in sids:
            files.add(sids_to_files.get(s, s))
    print(f"[{grp['Domain'].iloc[0]:16s}] {cid} ({len(grp)} Qs) -> Files: {list(files)}")
