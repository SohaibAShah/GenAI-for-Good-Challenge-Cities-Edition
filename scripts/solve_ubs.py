import pandas as pd
import numpy as np
import openpyxl

csv_path = "sources/SRC_e962e3fc4df4__urban_building_stock_datasets_21022024.csv"
excel_path = "sources/SRC_89ab1f7a4441__ReadMe_21022024.xlsx"

print("Loading full CSV...")
df = pd.read_csv(csv_path)
print("Loaded full CSV. Shape:", df.shape)

# Let's inspect Case 1: cohorts-and-comparison-scope
print("\n=======================================================")
print("--- CASE 1: cohorts-and-comparison-scope ---")
# Q1: 1724856f: CSV lines 3 and 4 are both Detached with same area-field value. What is percentage EUI change from line 4 to line 3? Can I attribute entire change just to HVAC?
# Note: CSV line 1 is header, so line 3 is df.iloc[1], line 4 is df.iloc[2]
row_l3 = df.iloc[1] # line 3
row_l4 = df.iloc[2] # line 4
print("Line 3 (iloc 1):", row_l3["Building_Type"], row_l3["Total_Building_Area"], "EUI:", row_l3["Energy_Use_Intensity"], "HVAC:", row_l3["HVAC_Efficiency"])
print("Line 4 (iloc 2):", row_l4["Building_Type"], row_l4["Total_Building_Area"], "EUI:", row_l4["Energy_Use_Intensity"], "HVAC:", row_l4["HVAC_Efficiency"])
diff_cols = [c for c in df.columns if row_l3[c] != row_l4[c]]
print("Columns that differ between line 3 and line 4:", diff_cols)
eui_l3 = row_l3["Energy_Use_Intensity"]
eui_l4 = row_l4["Energy_Use_Intensity"]
pct_change_4_to_3 = ((eui_l3 - eui_l4) / eui_l4) * 100.0
print(f"EUI line 4: {eui_l4:.4f}, line 3: {eui_l3:.4f}, change from l4 to l3: {pct_change_4_to_3:.2f}%")

# Q2: 1f683eb8: Weather-group mean EUIs vs all-row mean
weather_groups = df.groupby("Weather_File")["Energy_Use_Intensity"].agg(["count", "mean"])
print("Weather groups:\n", weather_groups)
actual_all_mean = df["Energy_Use_Intensity"].mean()
equal_weighted_mean = weather_groups["mean"].mean()
print(f"Actual all-row mean: {actual_all_mean:.4f} ({actual_all_mean:.2f})")
print(f"Equal-weighted mean of the two groups: {equal_weighted_mean:.4f} ({equal_weighted_mean:.2f})")

# Q3: 675135cc: Simple_Building_Energy_Rating disagrees with first letter of Building_Energy_Rating
ber_first = df["Building_Energy_Rating"].astype(str).str[0]
sber = df["Simple_Building_Energy_Rating"].astype(str)
disagreements = (ber_first != sber).sum()
print(f"Rows where SBER != first letter of BER: {disagreements}")

# Q4: cd0ab38e: Within Historical weather only, mean EUI for Renewable_Energy_Usage=No and Yes
hist_df = df[df["Weather_File"].str.contains("Historical", case=False, na=False)]
mean_no = hist_df[hist_df["Renewable_Energy_Usage"] == "No"]["Energy_Use_Intensity"].mean()
mean_yes = hist_df[hist_df["Renewable_Energy_Usage"] == "Yes"]["Energy_Use_Intensity"].mean()
diff_yes_no = mean_yes - mean_no
print(f"Historical: Mean No = {mean_no:.4f} ({mean_no:.2f}), Mean Yes = {mean_yes:.4f} ({mean_yes:.2f}), Yes - No = {diff_yes_no:.4f} ({diff_yes_no:.2f})")


print("\n=======================================================")
print("--- CASE 2: component-and-factor-reconciliation ---")
# Q1: 26d00e48: CSV line 2 formula check
# Formula: (Total_Heating_Energy/HVAC_Efficiency × Heating_Primary_Conversion_Factor + Total_Electricity_Energy × Electricity_Primary_Conversion_Factor)/Total_Building_Area
row_l2 = df.iloc[0] # line 2
calc_eui = ( (row_l2["Total_Heating_Energy"] / row_l2["HVAC_Efficiency"]) * row_l2["Heating_Primary_Conversion_Factor"] + row_l2["Total_Electricity_Energy"] * row_l2["Electricity_Primary_Conversion_Factor"] ) / row_l2["Total_Building_Area"]
reported_eui = row_l2["Energy_Use_Intensity"]
print(f"Line 2: Calc EUI = {calc_eui:.4f} ({calc_eui:.2f}), Reported EUI = {reported_eui:.4f} ({reported_eui:.2f}), Matches? {round(calc_eui, 2) == round(reported_eui, 2)}")

# Q2: 6bacba06: CSV line 3, does lighting + equipment - PV reproduce Total_Electricity_Energy?
# line 3 is df.iloc[1]
calc_elec = row_l3["Interior_Lighting_Energy"] + row_l3["Interior_Equipment_Energy"] - row_l3["Photovoltaic_Power"]
reported_elec = row_l3["Total_Electricity_Energy"]
gap_elec = calc_elec - reported_elec
print(f"Line 3: Lighting ({row_l3['Interior_Lighting_Energy']}) + Equip ({row_l3['Interior_Equipment_Energy']}) - PV ({row_l3['Photovoltaic_Power']}) = {calc_elec:.2f}")
print(f"Reported Total_Electricity_Energy: {reported_elec:.2f}, Gap (calc - reported): {gap_elec:.2f}")

# Q3: 884b9cbd: First data record (line 2), add Heating_Energy and Water_Systems_Energy
sum_heat_water = row_l2["Heating_Energy"] + row_l2["Water_Systems_Energy"]
reported_total_heat = row_l2["Total_Heating_Energy"]
diff_heat = sum_heat_water - reported_total_heat
print(f"Line 2: Heating_Energy ({row_l2['Heating_Energy']}) + Water ({row_l2['Water_Systems_Energy']}) = {sum_heat_water:.2f}")
print(f"Reported Total_Heating_Energy: {reported_total_heat:.2f}, Gap: {diff_heat:.2f}")

# Q4: f3229933: Should I add Total_Heating_Energy, Heating_Energy and Water_Systems_Energy together?
# No, Total_Heating_Energy already includes heating and water (as ReadMe states: 'The total annual energy usage for heating incudle heating and water'). Adding them double counts!


print("\n=======================================================")
print("--- CASE 3: coverage-and-identity ---")
# Q1: 0c1794db: Distinct values of Total_Building_Area
unique_areas = df["Total_Building_Area"].nunique()
print(f"Distinct Total_Building_Area values: {unique_areas} out of {len(df)} rows")

# Q2: 332b362d: Mismatching headers between workbook and CSV for heating
# ReadMe has 'Heating_Usage', CSV has 'Heating_Energy'
print("ReadMe row 23 param name vs CSV column name: 'Heating_Usage' vs 'Heating_Energy'")

# Q3: 4f8a6762: Total data rows in version 3 CSV
print(f"Total data rows in v3 CSV: {len(df)}")

# Q4: e09a874e: Row counts for Historical and 2030 weather cases
weather_counts = df["Weather_File"].value_counts()
print("Weather file counts:\n", weather_counts)


print("\n=======================================================")
print("--- CASE 4: dictionary-and-dimensional-checks ---")
# Q1: 0e5910dd: Unit given to Total_Building_Area in workbook
wb = openpyxl.load_workbook(excel_path)
ws = wb["ReadMe"]
for r in range(1, 35):
    if ws.cell(r, 1).value == "Total_Building_Area":
        print("Total_Building_Area unit in ReadMe:", ws.cell(r, 4).value)

# Q2: 3f57d36f: Occupancy_Level unit in workbook
for r in range(1, 35):
    if ws.cell(r, 1).value == "Occupancy_Level":
        print("Occupancy_Level unit in ReadMe:", ws.cell(r, 4).value)

# Q3: 50c85974: Photovoltaic_Power unit in dictionary
for r in range(1, 35):
    if ws.cell(r, 1).value == "Photovoltaic_Power":
        print("Photovoltaic_Power unit in ReadMe:", ws.cell(r, 4).value)

# Q4: ee1d88fb: HVAC parameter range in CSV vs workbook (0.45 to 4)
min_hvac = df["HVAC_Efficiency"].min()
max_hvac = df["HVAC_Efficiency"].max()
below_range = (df["HVAC_Efficiency"] < 0.45).sum()
above_range = (df["HVAC_Efficiency"] > 4.0).sum()
print(f"HVAC in CSV: min = {min_hvac}, max = {max_hvac}. Below 0.45: {below_range}, Above 4.0: {above_range}")


print("\n=======================================================")
print("--- CASE 5: hypothetical-services-and-unit-conversion ---")
# Q1: 125fe809: Lighting density first data record (line 2), 160.5 m2, 2670 hours/year
# Line 2 Lighting_Density is in W/m2
ld = row_l2["Lighting_Density"]
power_w = ld * 160.5 # Watts
power_kw = power_w / 1000.0 # kW
annual_kwh = power_kw * 2670 # kWh
print(f"Lighting Density: {ld} W/m2. For 160.5 m2: Power = {power_w:.2f} W ({power_kw:.4f} kW). Annual energy = {annual_kwh:.2f} kWh")

# Q2: 300bf545: Hot-water rate first record, 160.5 m2, 365 days. water density 1 kg/L, cp 4.186 kJ/(kg*K), deltaT 35 K, boiler eff 0.8.
# Domestic_Hot_Water_Usage in L/(m2*day)
dhw_rate = row_l2["Domestic_Hot_Water_Usage"]
litres_day = dhw_rate * 160.5
litres_year = litres_day * 365
# Heat energy Q = m * cp * deltaT
# m in kg = litres_year * 1 kg/L
# cp = 4.186 kJ/(kg*K)
# deltaT = 35 K
q_kj = litres_year * 1.0 * 4.186 * 35.0 # kJ
# Convert kJ to kWh: 1 kWh = 3600 kJ
q_kwh_useful = q_kj / 3600.0
q_kwh_input = q_kwh_useful / 0.8
print(f"DHW rate: {dhw_rate}. Litres/year: {litres_year:.2f}. Useful energy: {q_kwh_useful:.2f} kWh, Input energy: {q_kwh_input:.2f} kWh")

# Q3: 7320ef84: 160.5 m2, 365 days, litres/day and litres/year
print(f"Litres per day: {litres_day:.2f} L/day, Litres per year: {litres_year:.2f} L/year")

# Q4: c718ec3d: 41.2 m2 wall, Window_to_Wall_Ratio lines 3 and 4.
wwr_l3 = row_l3["Window_to_Wall_Ratio"]
wwr_l4 = row_l4["Window_to_Wall_Ratio"]
# Note: Is WWR given as percentage (e.g. 20 for 20%) or decimal? Let's check:
print(f"WWR line 3: {wwr_l3}, line 4: {wwr_l4}")
# If percentage, glazed area = 41.2 * (WWR / 100) or 41.2 * WWR
area_gl_l3 = 41.2 * (wwr_l3 / 100.0 if wwr_l3 > 1 else wwr_l3)
area_gl_l4 = 41.2 * (wwr_l4 / 100.0 if wwr_l4 > 1 else wwr_l4)
inc_gl = area_gl_l4 - area_gl_l3
print(f"Glazed area l3: {area_gl_l3:.2f} m2, l4: {area_gl_l4:.2f} m2, increase: {inc_gl:.2f} m2")


print("\n=======================================================")
print("--- CASE 6: shortlisting-and-precision ---")
# Shortlist: Historical weather, Terraced type, renewable usage Yes, HVAC_Efficiency >= 3.5, Wall_Insulation_U-Value <= 0.35.
# Rank by full-precision Energy_Use_Intensity ascending, then CSV line number.
# Note: CSV line number = index + 2 (since header is line 1, df.index 0 is line 2)
df["csv_line"] = df.index + 2

cond = (
    (df["Weather_File"].str.contains("Historical", case=False, na=False)) &
    (df["Building_Type"] == "Terraced") &
    (df["Renewable_Energy_Usage"] == "Yes") &
    (df["HVAC_Efficiency"] >= 3.5) &
    (df["Wall_Insulation_U-Value"] <= 0.35)
)
shortlist = df[cond].copy()
print(f"Total shortlisted rows: {len(shortlist)}")

# Q1: 3534cde7: Someone wants to add upper HVAC bound of 4 from workbook. How many currently shortlisted rows excluded, how many remain?
excluded = (shortlist["HVAC_Efficiency"] > 4.0).sum()
remaining = len(shortlist) - excluded
print(f"Excluded by HVAC <= 4: {excluded}, Remaining: {remaining}")

# Q2: 5fece190: How many simulation rows meet this shortlist?
# len(shortlist)

# Q4: ff5faa73: Which shortlisted simulation first for lowest EUI? CSV line and reported EUI.
sl_sorted_fp = shortlist.sort_values(by=["Energy_Use_Intensity", "csv_line"], ascending=[True, True])
first_row = sl_sorted_fp.iloc[0]
print(f"Lowest EUI (full precision): CSV line {first_row['csv_line']}, EUI = {first_row['Energy_Use_Intensity']:.4f} ({first_row['Energy_Use_Intensity']})")

# Q3: 8ae7968d: Review 36 shortlisted configurations.
# Compare 36th record under full precision vs rounding EUI to 2 decimals first:
rec_36_fp = sl_sorted_fp.iloc[35] # 0-indexed 35 is 36th record

sl_rounded = shortlist.copy()
sl_rounded["eui_round"] = sl_rounded["Energy_Use_Intensity"].round(2)
sl_sorted_round = sl_rounded.sort_values(by=["eui_round", "csv_line"], ascending=[True, True])
rec_36_round = sl_sorted_round.iloc[35]

print(f"36th record full precision: CSV line {rec_36_fp['csv_line']}, EUI = {rec_36_fp['Energy_Use_Intensity']:.4f}")
print(f"36th record rounded: CSV line {rec_36_round['csv_line']}, EUI = {rec_36_round['Energy_Use_Intensity']:.4f} (rounded: {rec_36_round['eui_round']})")
print(f"Do they select same record? {rec_36_fp['csv_line'] == rec_36_round['csv_line']}")
