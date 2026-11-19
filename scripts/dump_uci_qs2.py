import pandas as pd

df = pd.read_csv('Test.csv')
for cid in [
    'uci-efficiency-multiobjective-decisions',
    'uci-efficiency-orientation-screening',
    'uci-efficiency-source-concordance-and-provenance',
    'uci-efficiency-summaries-and-denominators',
    'uci-efficiency-workbook-coverage'
]:
    print(f"\n=== {cid} ===")
    sub = df[df['Case_ID'] == cid]
    for _, r in sub.iterrows():
        print(f"[{r['ID']}] {r['Question']}")
