import pandas as pd
c22 = pd.read_csv('sources/SRC_7001d790487c__certificates-2022.csv')
c23 = pd.read_csv('sources/SRC_132890ec7ad3__certificates-2023.csv')
c25 = pd.read_csv('sources/SRC_cbb06cd08102__certificates-2025.csv')

print("2022 IDs:")
print(c22[['ID', 'Building', 'SEAI Number']].head(10))

print("2023 IDs:")
print(c23[['ID', 'Building', 'SEAI Number']].head(10))

print("2025 IDs:")
print(c25[['ID', 'Building', 'SEAI Number']].head(10))

# What is Civic Offices row across all three?
print("\nCivic Offices in 2022:")
print(c22[c22['Building']=='Civic Offices'])
print("\nCivic Offices in 2023:")
print(c23[c23['Building']=='Civic Offices'])
print("\nCivic Offices in 2025:")
print(c25[c25['Building']=='Civic Offices'])
