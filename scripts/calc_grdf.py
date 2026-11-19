import pandas as pd
import numpy as np

# Load the monthly dataset
df_month = pd.read_csv("sources/SRC_2c622d61f6e8__records.csv", sep=None, engine='python')
# Clean BOM if present
df_month.columns = [c.lstrip('\ufeff') for c in df_month.columns]

# Load the regional dataset
df_reg = pd.read_csv("sources/SRC_d760112284e3__records.csv", sep=None, engine='python')
df_reg.columns = [c.lstrip('\ufeff') for c in df_reg.columns]

print("--- Monthly 2024 Analysis ---")
df_2024 = df_month[df_month['annee'] == 2024].sort_values('mois')
print(f"Months in 2024: {len(df_2024)}")

# 1. Roll up all twelve months of 2024 (raw and corrected in TWh, diff in GWh)
raw_2024_gwh = df_2024['consommation_brute_grdf'].sum()
corr_2024_gwh = df_2024['consommation_corrigee_grdf'].sum()
diff_2024_gwh = corr_2024_gwh - raw_2024_gwh
raw_2024_twh = raw_2024_gwh / 1000.0
corr_2024_twh = corr_2024_gwh / 1000.0
print(f"2024 Total Raw: {raw_2024_twh:.2f} TWh ({raw_2024_gwh:.2f} GWh)")
print(f"2024 Total Corrected: {corr_2024_twh:.2f} TWh ({corr_2024_gwh:.2f} GWh)")
print(f"Difference: {diff_2024_gwh:.2f} GWh")

# 2. January 2024
jan_2024 = df_2024[df_2024['mois'] == 1].iloc[0]
jan_raw = jan_2024['consommation_brute_grdf']
jan_corr = jan_2024['consommation_corrigee_grdf']
jan_adj = jan_corr - jan_raw
jan_pct = (jan_adj / jan_raw) * 100.0
print(f"\nJan 2024: Raw = {jan_raw:.2f} GWh, Corrected = {jan_corr:.2f} GWh, Adj = {jan_adj:.2f} GWh ({jan_pct:.2f}%)")

# 3. Month in 2024 with biggest published climate correction in magnitude
df_2024['abs_corr'] = df_2024['correction_climatique_grdf'].abs()
max_corr_row = df_2024.loc[df_2024['abs_corr'].idxmax()]
print(f"\nBiggest correction month in 2024: Month {int(max_corr_row['mois'])}, Signed correction = {max_corr_row['correction_climatique_grdf']:.2f} GWh")

# 4. Percentage of raw GRDF consumption is climate-corrected total
pct_annual = (corr_2024_gwh / raw_2024_gwh) * 100.0
print(f"\n2024 Corrected as % of Raw: {pct_annual:.2f}%")

# 5. July 2026 row reconciliation
july_2026 = df_month[(df_month['annee'] == 2026) & (df_month['mois'] == 7)]
print(f"\nJuly 2026 present? {len(july_2026)}")
if len(july_2026) > 0:
    r26 = july_2026.iloc[0]
    print(f"Raw: {r26['consommation_brute_grdf']}, Corr: {r26['consommation_corrigee_grdf']}, Published correction: {r26['correction_climatique_grdf']}")
    print(f"Corr - Raw: {r26['consommation_corrigee_grdf'] - r26['consommation_brute_grdf']}")

print("\n--- Regional Analysis ---")
# Filter residential: libelle_grand_secteur_activite == 'Résidentiel'
res_idf_23 = df_reg[(df_reg['annee_consommation'] == 2023) & 
                    (df_reg['libelle_region_administrative'] == 'ILE-DE-FRANCE') &
                    (df_reg['libelle_grand_secteur_activite'] == 'Résidentiel')]
print(f"IDF 2023 Residential Rows: {len(res_idf_23)}")
conso_idf_23_mwh = res_idf_23['consommation_annuelle_en_mwh'].sum()
pts_idf_23 = res_idf_23['nombre_points_de_livraison'].sum()
kwh_per_pt_idf_23 = (conso_idf_23_mwh * 1000.0) / pts_idf_23
mwh_per_pt_idf_23 = conso_idf_23_mwh / pts_idf_23
print(f"IDF 2023 Res: Conso = {conso_idf_23_mwh:,.2f} MWh, Points = {pts_idf_23:,}, Per point = {kwh_per_pt_idf_23:.1f} kWh ({mwh_per_pt_idf_23:.2f} MWh)")

# IDF 2022
res_idf_22 = df_reg[(df_reg['annee_consommation'] == 2022) & 
                    (df_reg['libelle_region_administrative'] == 'ILE-DE-FRANCE') &
                    (df_reg['libelle_grand_secteur_activite'] == 'Résidentiel')]
conso_idf_22_mwh = res_idf_22['consommation_annuelle_en_mwh'].sum()
pts_idf_22 = res_idf_22['nombre_points_de_livraison'].sum()
kwh_per_pt_idf_22 = (conso_idf_22_mwh * 1000.0) / pts_idf_22
mwh_per_pt_idf_22 = conso_idf_22_mwh / pts_idf_22
pct_change_conso = ((conso_idf_23_mwh - conso_idf_22_mwh) / conso_idf_22_mwh) * 100.0
pct_change_per_pt = ((kwh_per_pt_idf_23 - kwh_per_pt_idf_22) / kwh_per_pt_idf_22) * 100.0
print(f"IDF 2022 Res: Conso = {conso_idf_22_mwh:,.2f} MWh, Points = {pts_idf_22:,}, Per point = {kwh_per_pt_idf_22:.1f} kWh ({mwh_per_pt_idf_22:.2f} MWh)")
print(f"IDF 2022->2023: Total conso change = {pct_change_conso:.2f}%, Per point change = {pct_change_per_pt:.2f}%")

# Bretagne 2023
res_bret_23 = df_reg[(df_reg['annee_consommation'] == 2023) & 
                     (df_reg['libelle_region_administrative'] == 'BRETAGNE') &
                     (df_reg['libelle_grand_secteur_activite'] == 'Résidentiel')]
conso_bret_23_mwh = res_bret_23['consommation_annuelle_en_mwh'].sum()
pts_bret_23 = res_bret_23['nombre_points_de_livraison'].sum()
mwh_per_pt_bret_23 = conso_bret_23_mwh / pts_bret_23
pct_diff_idf_bret = ((mwh_per_pt_idf_23 - mwh_per_pt_bret_23) / mwh_per_pt_bret_23) * 100.0
print(f"Bretagne 2023 Res: Conso = {conso_bret_23_mwh:,.2f} MWh, Points = {pts_bret_23:,}, Per point = {mwh_per_pt_bret_23:.2f} MWh")
print(f"IDF vs Bretagne diff: {pct_diff_idf_bret:.2f}% (Bretagne baseline)")

