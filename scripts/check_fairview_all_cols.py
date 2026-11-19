import json, pandas as pd
with open('sources/SRC_a9426f7d7b10__DCC.json') as f:
    df = pd.DataFrame(json.load(f))

# Check where Fairview Park appears in any column
for col in df.columns:
    c_matches = df[col].astype(str).str.contains('Fairview Park', case=False).sum()
    if c_matches > 0:
        print(f"Column {col} has {c_matches} matches")

# Let's check Area column specifically
print("Area column value counts for Fairview:")
print(df['Area'].loc[df['Area'].astype(str).str.contains('Fairview', case=False)].value_counts())

# What rows match 'Fairview' in Street?
# Fairview Park (451) + Fairview Strand (10) = 461.
# What about 454? Let's check:
# 451 + 3 = 454! Which 3 rows?
m_451 = df['Street'] == 'Fairview Park'
# Is there another field where Fairview Park appears 454 times? Or Fairview Park in Area?
