import pandas as pd

df = pd.read_csv('Test.csv')
cases = [
    'c6891699-3325-4d48-8232-9c1f62795814',
    '97e42935-373a-4fd5-aca5-58a2347fa705',
    'b001176d-7ef5-4b7d-831a-0e80ca450962',
    'e487e7dc-5250-4309-b317-1f476706dd13'
]

for cid in cases:
    grp = df[df['Case_ID'] == cid]
    print("="*60)
    print(f"CASE: {cid} ({grp['Domain'].iloc[0]})")
    for _, r in grp.iterrows():
        print(f"  ID: {r['ID']}")
        print(f"  Q: {r['Question']}")
        print(f"  Context: {r['Context']}")
