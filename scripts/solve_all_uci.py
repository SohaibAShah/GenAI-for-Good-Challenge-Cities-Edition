import pandas as pd
import numpy as np
import openpyxl
import json

wb_path = "sources/SRC_5d3e57420268__ENB2012_data.xlsx"
csv_path = "sources/SRC_a08b15340994__data.csv"
meta_path = "sources/SRC_584fe4da9221__Metadata.json"

wb = openpyxl.load_workbook(wb_path, data_only=True)
print("Sheet names:", wb.sheetnames)
ws = wb['Φύλλο1']

# Load data table A1:J769
data = []
for row in ws.iter_rows(min_row=1, max_row=769, min_col=1, max_col=10, values_only=True):
    data.append(row)

header = data[0]
df_wb = pd.DataFrame(data[1:], columns=header)
for col in df_wb.columns:
    df_wb[col] = pd.to_numeric(df_wb[col])

df_csv = pd.read_csv(csv_path)

print(f"Workbook rows: {len(df_wb)}, cols: {df_wb.columns.tolist()}")
print(f"CSV rows: {len(df_csv)}, cols: {df_csv.columns.tolist()}")

print("="*60)
print("1. uci-efficiency-codes-and-design-grid")
# Q1: 4d96b5e9-bd18-4732-b3f0-3df0f60a1324: Which orientation codes actually occur in X6? Does the supplied catalogue tell us which one means north?
print("X6 unique values:", sorted(df_wb['X6'].unique().tolist()))
with open(meta_path) as f:
    meta = json.load(f)
for v in meta['data']['variables']:
    if v['name'] == 'X6':
        print("X6 metadata:", v)
# Q2: 5681338e-d065-411c-bd8d-819de2da3453: Hold every feature except X6 fixed. How many matched groups does that create, and does every group include all four recorded orientations?
other_features = ['X1', 'X2', 'X3', 'X4', 'X5', 'X7', 'X8']
groups = df_wb.groupby(other_features)
print(f"Matched groups holding all except X6 fixed: {len(groups)}")
all_have_4 = all(len(g['X6'].unique()) == 4 for _, g in groups)
print(f"Does every group include all four recorded orientations? {all_have_4}")
# Q3: 78c765f9-ce5a-4215-9be0-178278627d02: The interface lists four X7 values and six X8 values. Can I assume all 24 pairs are present? How many distinct pairs actually occur, and when does distribution code 0 occur?
x7_vals = sorted(df_wb['X7'].unique())
x8_vals = sorted(df_wb['X8'].unique())
pairs = df_wb[['X7', 'X8']].drop_duplicates()
print(f"Distinct (X7, X8) pairs: {len(pairs)}")
print(pairs.sort_values(by=['X7', 'X8']))
print("When X7 == 0, X8 values:", df_wb[df_wb['X7'] == 0]['X8'].unique())
print("When X8 == 0, X7 values:", df_wb[df_wb['X8'] == 0]['X7'].unique())

print("="*60)
print("2. uci-efficiency-geometry-field-reconciliation")
# Q1: 9c6c053b-075a-4f49-ae45-eda77edb0423: For worksheet row 2, what is X4 as a percentage of X2? Also, how far is X3 + X4 below X2 in the native numeric values?
# Row 2 in worksheet is index 0 in df_wb
r2 = df_wb.iloc[0]
print("Row 2 (first data row):", r2.to_dict())
x4_pct_x2 = (r2['X4'] / r2['X2']) * 100.0
x3_plus_x4 = r2['X3'] + r2['X4']
diff_x2 = r2['X2'] - x3_plus_x4
print(f"Row 2: X4 as % of X2: {x4_pct_x2:.2f}% (unrounded {x4_pct_x2})")
print(f"Row 2: X3 + X4 = {x3_plus_x4}, X2 = {r2['X2']}, below X2 by: {diff_x2}")

# Q2: a917ea1a-73fa-401d-af5f-dd78aa498f2b: Before I reuse the geometry fields, check the numerical identity X2 = X3 + 2 × X4 across the data table. How many configurations violate it?
violations = (np.abs(df_wb['X2'] - (df_wb['X3'] + 2 * df_wb['X4'])) > 1e-6).sum()
print(f"Configurations violating X2 = X3 + 2 * X4: {violations}")

# Q3: b31a0aa5-d8f8-4795-a905-f75bf73f9615: For each compactness value X1, how many different X2 values are represented? Does this table let us vary compactness while keeping X2 fixed to isolate a compactness-only effect?
for x1, g in df_wb.groupby('X1'):
    print(f"X1={x1}: distinct X2 count={g['X2'].nunique()}, X2 values={g['X2'].unique().tolist()}")

print("="*60)
print("3. uci-efficiency-glazing-contrasts")
# Q1: 094b1a00-0341-464e-8bc8-0d46eca99ab5: At X1 = 0.98 and X6 = 2, compare mean Y1 for X7 = 0 with mean Y1 for X7 = 0.10. Can we call this a matched comparison with the same glazing-distribution setting?
sub1 = df_wb[(df_wb['X1'] == 0.98) & (df_wb['X6'] == 2)]
mean_y1_x7_0 = sub1[sub1['X7'] == 0]['Y1'].mean()
mean_y1_x7_10 = sub1[sub1['X7'] == 0.10]['Y1'].mean()
print(f"At X1=0.98, X6=2: mean Y1 for X7=0 is {mean_y1_x7_0:.2f}, for X7=0.10 is {mean_y1_x7_10:.2f}")
print("X8 values for X7=0:", sub1[sub1['X7'] == 0]['X8'].tolist())
print("X8 values for X7=0.10:", sub1[sub1['X7'] == 0.10]['X8'].tolist())

# Q2: 24e7193a-c829-4015-bb02-c38a492ab016: For X1 = 0.74, X6 = 2 and X7 = 0.40, which X8 setting gives the smallest Y2, and what is that response? Include ties if present.
sub2 = df_wb[(df_wb['X1'] == 0.74) & (df_wb['X6'] == 2) & (df_wb['X7'] == 0.40)]
print("sub2:\n", sub2[['X8', 'Y2']])
min_y2 = sub2['Y2'].min()
min_x8 = sub2[sub2['Y2'] == min_y2]['X8'].tolist()
print(f"Smallest Y2 is {min_y2} at X8={min_x8}")

# Q3: 4bae11fa-4bef-4534-a5a5-710394f85ef1: Keep X1 = 0.74, X6 = 2 and X8 = 1. How does Y1 change when X7 goes from 0.10 to 0.40? Give both Y1 values and percentage change relative to Y1 in the X7 = 0.10 configuration.
sub3_10 = df_wb[(df_wb['X1'] == 0.74) & (df_wb['X6'] == 2) & (df_wb['X8'] == 1) & (df_wb['X7'] == 0.10)]
sub3_40 = df_wb[(df_wb['X1'] == 0.74) & (df_wb['X6'] == 2) & (df_wb['X8'] == 1) & (df_wb['X7'] == 0.40)]
y1_10 = sub3_10['Y1'].iloc[0]
y1_40 = sub3_40['Y1'].iloc[0]
pct_chg = ((y1_40 - y1_10) / y1_10) * 100.0
print(f"Y1 at X7=0.10: {y1_10}, at X7=0.40: {y1_40}, change: {pct_chg:.2f}% (diff: {y1_40 - y1_10:.2f})")

print("="*60)
print("4. uci-efficiency-multiobjective-decisions")
# Check the 3 questions for multiobjective decisions
