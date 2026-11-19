import pandas as pd
c22 = pd.read_csv('sources/SRC_7001d790487c__certificates-2022.csv')
c23 = pd.read_csv('sources/SRC_132890ec7ad3__certificates-2023.csv')
c25 = pd.read_csv('sources/SRC_cbb06cd08102__certificates-2025.csv')

print("All fire stations in 2022, 2023, 2025:")
for yr, df in [('2022', c22), ('2023', c23), ('2025', c25)]:
    fs = df[df['Building'].str.contains('Fire', case=False)]
    print(f"{yr} Fire stations:")
    for _, r in fs.iterrows():
        print(f"  ID: {r['ID']}, Building: {r['Building']}")

# What if someone joined on row index / order?
# In 2022, row 0 is Civic Offices, row 1 is Tara Street Fire Station.
# In 2025, row 23 is Dolphin's Barn Fire Station, etc.
# Check what ID 852 is:
# In 2023, Civic Offices is 852.
# In 2022, City Hall is 850, Tara Street Fire Station is 17...
# Let's check if there is an ID overlap:
for b in c25['Building']:
    id22 = c22[c22['Building']==b]['ID'].values
    id23 = c23[c23['Building']==b]['ID'].values
    id25 = c25[c25['Building']==b]['ID'].values
    if len(id22) and len(id23) and (id22[0] != id23[0] or id23[0] != id25[0]):
        print(f"Mismatch for {b}: 2022={id22[0]}, 2023={id23[0]}, 2025={id25[0]}")
