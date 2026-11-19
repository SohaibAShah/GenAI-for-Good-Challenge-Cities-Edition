import pandas as pd
df_reg = pd.read_csv("sources/SRC_d760112284e3__records.csv", sep=None, engine='python')
df_reg.columns = [c.lstrip('\ufeff') for c in df_reg.columns]

print("Regions in df_reg:")
print(df_reg['libelle_region_administrative'].dropna().unique())

print("\nSectors in df_reg:")
print(df_reg['libelle_grand_secteur_activite'].dropna().unique())

print("\nYears in df_reg:")
print(df_reg['annee_consommation'].dropna().unique())
