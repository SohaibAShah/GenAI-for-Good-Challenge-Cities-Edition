import pandas as pd

df = pd.read_csv('Test.csv')
cases = [
    'f1872566-4922-49e3-8ffe-a683b72bfdcd',
    '65b1f712-b580-4ddf-8a70-5ecf5841c60c',
    'a380f914-6d46-4e67-95bc-3fbdfc70aec3',
    'e0e1798f-fcf0-446e-a631-ed0dcd33ad73'
]

for cid in cases:
    grp = df[df['Case_ID'] == cid]
    print("="*60)
    print(f"CASE: {cid} ({grp['Domain'].iloc[0]})")
    for _, r in grp.iterrows():
        print(f"  ID: {r['ID']}")
        print(f"  Q: {r['Question']}")
        print(f"  Context: {r['Context']}")
