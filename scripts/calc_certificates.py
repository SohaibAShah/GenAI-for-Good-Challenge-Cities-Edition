import pandas as pd
import numpy as np

c22 = pd.read_csv("sources/SRC_7001d790487c__certificates-2022.csv")
c23 = pd.read_csv("sources/SRC_132890ec7ad3__certificates-2023.csv")
c25 = pd.read_csv("sources/SRC_cbb06cd08102__certificates-2025.csv")

print(f"2022 columns: {c22.columns.tolist()}")
print(f"2023 columns: {c23.columns.tolist()}")
print(f"2025 columns: {c25.columns.tolist()}")

print(f"2022 rows: {len(c22)}, 2023 rows: {len(c23)}, 2025 rows: {len(c25)}")

# Common cohort present in all three snapshots
common_names = set(c22['Building']).intersection(set(c23['Building'])).intersection(set(c25['Building']))
print(f"Common buildings across all 3 years: {len(common_names)}")

# Q1: Simple vs weighted electricity average in 2023 and 2025 for common cohort
c23_com = c23[c23['Building'].isin(common_names)]
c25_com = c25[c25['Building'].isin(common_names)]

simple_23 = c23_com['Electricity kWh/m²/yr'].mean()
simple_25 = c25_com['Electricity kWh/m²/yr'].mean()

weight_23 = (c23_com['Total m²'] * c23_com['Electricity kWh/m²/yr']).sum() / c23_com['Total m²'].sum()
weight_25 = (c25_com['Total m²'] * c25_com['Electricity kWh/m²/yr']).sum() / c25_com['Total m²'].sum()

print("\n--- Q1: Simple vs Weighted Electricity Average ---")
print(f"2023: Simple = {simple_23:.2f} kWh/m², Weighted = {weight_23:.2f} kWh/m²")
print(f"2025: Simple = {simple_25:.2f} kWh/m², Weighted = {weight_25:.2f} kWh/m²")
print(f"Simple change: {((simple_25 - simple_23)/simple_23)*100:.2f}%")
print(f"Weighted change: {((weight_25 - weight_23)/weight_23)*100:.2f}%")

# Q2: Annualised heating-plus-electricity proxy: all rows vs common cohort (2023 to 2025)
# proxy = floor_area * (heating_intensity + electricity_intensity)
c23['proxy'] = c23['Total m²'] * (c23['Heating kWh/m²/yr'] + c23['Electricity kWh/m²/yr'])
c25['proxy'] = c25['Total m²'] * (c25['Heating kWh/m²/yr'] + c25['Electricity kWh/m²/yr'])

tot_all_23 = c23['proxy'].sum()
tot_all_25 = c25['proxy'].sum()
pct_all = ((tot_all_25 - tot_all_23) / tot_all_23) * 100.0

c23_com = c23_com.copy()
c25_com = c25_com.copy()
c23_com['proxy'] = c23_com['Total m²'] * (c23_com['Heating kWh/m²/yr'] + c23_com['Electricity kWh/m²/yr'])
c25_com['proxy'] = c25_com['Total m²'] * (c25_com['Heating kWh/m²/yr'] + c25_com['Electricity kWh/m²/yr'])
tot_com_23 = c23_com['proxy'].sum()
tot_com_25 = c25_com['proxy'].sum()
pct_com = ((tot_com_25 - tot_com_23) / tot_com_23) * 100.0

print("\n--- Q2: Total vs Common Cohort Change 2023->2025 ---")
print(f"All listed: 2023 = {tot_all_23:,.2f} kWh, 2025 = {tot_all_25:,.2f} kWh, Change = {pct_all:.2f}%")
print(f"Common cohort: 2023 = {tot_com_23:,.2f} kWh, 2025 = {tot_com_25:,.2f} kWh, Change = {pct_com:.2f}%")

# Q3: 10% electricity cut in 2025: which building offers largest reduction? Is it highest intensity?
c25['elec_proxy'] = c25['Total m²'] * c25['Electricity kWh/m²/yr']
c25['cut_10'] = 0.10 * c25['elec_proxy']
largest_cut_bld = c25.loc[c25['cut_10'].idxmax()]
highest_int_bld = c25.loc[c25['Electricity kWh/m²/yr'].idxmax()]

print("\n--- Q3: 10% Electricity Cut ---")
print(f"Largest reduction building: {largest_cut_bld['Building']} with {largest_cut_bld['cut_10']:,.2f} kWh reduction (Proxy: {largest_cut_bld['elec_proxy']:,.2f} kWh, Intensity: {largest_cut_bld['Electricity kWh/m²/yr']:.2f})")
print(f"Highest intensity building: {highest_int_bld['Building']} (Intensity: {highest_int_bld['Electricity kWh/m²/yr']:.2f} kWh/m², Cut: {highest_int_bld['cut_10']:,.2f} kWh)")

# Q4: Coolock Swimming Pool vs Civic Offices heating proxy and intensity
coolock = c25[c25['Building'].str.contains('Coolock', case=False, na=False)].iloc[0]
civic = c25[c25['Building'].str.contains('Civic Offices', case=False, na=False)].iloc[0]
coolock_heat_proxy = coolock['Total m²'] * coolock['Heating kWh/m²/yr']
civic_heat_proxy = civic['Total m²'] * civic['Heating kWh/m²/yr']

print("\n--- Q4: Coolock vs Civic Offices Heating ---")
print(f"Coolock: Intensity = {coolock['Heating kWh/m²/yr']:.2f} kWh/m², Annual proxy = {coolock_heat_proxy:,.2f} kWh")
print(f"Civic Offices: Intensity = {civic['Heating kWh/m²/yr']:.2f} kWh/m², Annual proxy = {civic_heat_proxy:,.2f} kWh")

# Q5: Civic Offices 2022 vs 2025
c22['proxy'] = c22['Total m²'] * (c22['Heating kWh/m²/yr'] + c22['Electricity kWh/m²/yr'])
civic_22 = c22[c22['Building'].str.contains('Civic Offices', case=False, na=False)].iloc[0]
civic_25 = c25[c25['Building'].str.contains('Civic Offices', case=False, na=False)].iloc[0]
civic_pct = ((civic_25['proxy'] - civic_22['proxy']) / civic_22['proxy']) * 100.0

print("\n--- Q5: Civic Offices 2022 vs 2025 ---")
print(f"Civic Offices 2022 proxy: {civic_22['proxy']:,.2f} kWh")
print(f"Civic Offices 2025 proxy: {civic_25['proxy']:,.2f} kWh")
print(f"Change: {civic_pct:.2f}%")

