import json, pandas as pd
with open('sources/SRC_a9426f7d7b10__DCC.json') as f:
    df = pd.DataFrame(json.load(f))

s = df['Street'].dropna()
print('Exactly Fairview Park:', (s == 'Fairview Park').sum())
print('StartsWith Fairview Park:', s.str.startswith('Fairview Park').sum())
print('Contains Fairview Park (case-sensitive):', s.str.contains('Fairview Park').sum())
for val, cnt in s.value_counts().items():
    if 'fairview' in str(val).lower():
        print(f"'{val}': {cnt}")
