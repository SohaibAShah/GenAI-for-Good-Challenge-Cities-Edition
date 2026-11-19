import json
import pandas as pd

with open("sources/SRC_a9426f7d7b10__DCC.json") as f:
    data = json.load(f)

records = [feat['attributes'] for feat in data['features']]
df = pd.DataFrame(records)

# Q1: case-and-space normalization of Street
# Let's inspect street column
street_col = [c for c in df.columns if 'street' in c.lower() or 'road' in c.lower() or 'location' in c.lower()]
print("Street columns:", street_col)
if 'Street' in df.columns:
    # case and space normalization: strip and upper/lower and collapse spaces
    df['street_norm'] = df['Street'].astype(str).str.strip().str.lower().str.replace(r'\s+', ' ', regex=True)
    top_street = df['street_norm'].value_counts()
    print("Top normalized streets:\n", top_street.head(10))

# Q2: Fairview Park: 451 vs 454 records
# Search for fairview park in all text fields
fairview = df[df.apply(lambda row: row.astype(str).str.contains('Fairview Park', case=False).any(), axis=1)]
print(f"Total rows mentioning Fairview Park: {len(fairview)}")
for c in ['Street', 'Location', 'Address', 'Park', 'Site_Name']:
    if c in df.columns:
        print(f"Matches in {c}:", df[c].astype(str).str.contains('Fairview Park', case=False).sum())
