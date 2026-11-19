import pandas as pd

df = pd.read_csv('Test.csv')
berlin_cases = [
    'berlin-biodiversity-summaries',
    'berlin-coverage-and-boundaries',
    'berlin-crown-modelling',
    'berlin-dates-and-measurement-units',
    'berlin-identity-and-provenance',
    'berlin-missing-and-zero-values',
    'berlin-projected-geometry'
]

for cid in berlin_cases:
    sub = df[df['Case_ID'] == cid]
    print(f"\n==================== CASE: {cid} ({len(sub)} Qs) ====================")
    for idx, row in sub.iterrows():
        print(f"[{row['ID']}] {row['Question']}")
