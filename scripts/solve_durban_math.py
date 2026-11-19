import pandas as pd
import openpyxl
import json
import re

elec_wb = openpyxl.load_workbook("sources/SRC_2c00a653a45a__electricity-use-ethekwini.xlsx", data_only=True)
ws = elec_wb.active

data = []
for r in range(2, 43):
    vals = [ws.cell(r, c).value for c in range(1, 12)]
    data.append(vals)

cols = ['Year', 'Max_kVA', 'Growth_kVA', 'Energy_Sold_kWh', 'Growth_Sold', 'Energy_Purchased_kWh', 'Growth_Purchased', 'Loss_Pct', 'Power_Factor', 'Monthly_Load_Factor', 'Customers']
df = pd.DataFrame(data, columns=cols)
for c in cols[1:]:
    df[c] = pd.to_numeric(df[c])

print("="*60)
print("1. Largest Maximum kVA")
max_row = df.loc[df['Max_kVA'].idxmax()]
print(f"Largest max kVA: {max_row['Max_kVA']} in period {max_row['Year']}")

print("="*60)
print("2. 1997/1998 Peak Growth (deb66739-7394-48be-8abe-3f1b1c262f55)")
r96 = df[df['Year'] == '1996/1997'].iloc[0]
r97 = df[df['Year'] == '1997/1998'].iloc[0]
print(f"1996/1997 Max kVA: {r96['Max_kVA']}, 1997/1998 Max kVA: {r97['Max_kVA']}")
diff_97 = r97['Max_kVA'] - r96['Max_kVA']
print(f"Change: {diff_97} kVA, reported growth: {r97['Growth_kVA']}")

print("="*60)
print("3. Hypothetical Retrospective Screen (reported loss > 7% and customers >= 700,000)")
screen = df[(df['Loss_Pct'] > 0.07) & (df['Customers'] >= 700000)]
print("Qualifying periods:")
print(screen[['Year', 'Loss_Pct', 'Customers']])
print("Period labels:", screen['Year'].tolist())

print("="*60)
print("4. Customer Accounts & Energy Sold: 2007/2008 vs 2018/2019")
r07 = df[df['Year'] == '2007/2008'].iloc[0]
r18 = df[df['Year'] == '2018/2019'].iloc[0]
cust_chg = ((r18['Customers'] - r07['Customers']) / r07['Customers']) * 100.0
sold_chg = ((r18['Energy_Sold_kWh'] - r07['Energy_Sold_kWh']) / r07['Energy_Sold_kWh']) * 100.0
print(f"2007/2008: Customers={r07['Customers']}, Sold={r07['Energy_Sold_kWh']:.2f}")
print(f"2018/2019: Customers={r18['Customers']}, Sold={r18['Energy_Sold_kWh']:.2f}")
print(f"Customer accounts change: {cust_chg:.2f}% (from {r07['Customers']} to {r18['Customers']})")
print(f"Energy sold change: {sold_chg:.2f}% (from {r07['Energy_Sold_kWh']:.2f} to {r18['Energy_Sold_kWh']:.2f})")

print("="*60)
print("5. 2018/2019 Energy Sold per Customer")
sold_per_cust = r18['Energy_Sold_kWh'] / r18['Customers']
print(f"Sold per customer: {sold_per_cust:.2f} kWh (or {sold_per_cust/1000:.2f} MWh)")

print("="*60)
print("6. Peak power estimate in 2018/2019: P(kW) = S(kVA) * Power_Factor")
p_kw = r18['Max_kVA'] * r18['Power_Factor']
print(f"Max kVA = {r18['Max_kVA']}, Power factor = {r18['Power_Factor']}")
print(f"P = {p_kw:.2f} kW")

print("="*60)
print("7. FBE catalogue description / consumption test")
with open("sources/SRC_e7bcea2ef31f__CatalogueRecord.json") as f:
    cat = json.load(f)
text = json.dumps(cat)
# search 149, 150, or consumption
for m in re.finditer(r'150|kwh|consumption|free basic', text, re.I):
    start = max(0, m.start()-100)
    end = min(len(text), m.end()+150)
    print(text[start:end])
    print("-"*40)
