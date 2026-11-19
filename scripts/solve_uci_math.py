import pandas as pd
import numpy as np
import openpyxl
import json

wb_path = "sources/SRC_5d3e57420268__ENB2012_data.xlsx"
csv_path = "sources/SRC_a08b15340994__data.csv"
meta_path = "sources/SRC_584fe4da9221__Metadata.json"

wb = openpyxl.load_workbook(wb_path, data_only=True)
ws = wb['Φύλλο1']

# Physical worksheet row numbers: header is row 1, data starts at row 2, goes to 769.
# Let's read into dict keyed by physical row number (2 to 769)
rows_dict = {}
for r in range(2, 770):
    vals = [ws.cell(r, c).value for c in range(1, 11)]
    rows_dict[r] = {
        'row': r,
        'X1': vals[0], 'X2': vals[1], 'X3': vals[2], 'X4': vals[3],
        'X5': vals[4], 'X6': vals[5], 'X7': vals[6], 'X8': vals[7],
        'Y1': vals[8], 'Y2': vals[9]
    }

df_wb = pd.DataFrame(list(rows_dict.values()))
df_csv = pd.read_csv(csv_path)

print("="*60)
print("1. uci-efficiency-codes-and-design-grid")
# Q1: 4d96b5e9-bd18-4732-b3f0-3df0f60a1324
print("X6 codes:", sorted(df_wb['X6'].unique().tolist()))
# Q2: 5681338e-d065-411c-bd8d-819de2da3453
other_cols = ['X1', 'X2', 'X3', 'X4', 'X5', 'X7', 'X8']
grps = df_wb.groupby(other_cols)
print(f"Matched groups holding non-X6 fixed: {len(grps)}")
has_all_4 = all(set(g['X6']) == {2, 3, 4, 5} for _, g in grps)
print(f"Every group has all 4 orientations (2, 3, 4, 5): {has_all_4}")
# Q3: 78c765f9-ce5a-4215-9be0-178278627d02
pairs = df_wb[['X7', 'X8']].drop_duplicates().sort_values(by=['X7', 'X8'])
print(f"Distinct (X7, X8) pairs count: {len(pairs)}")
print(pairs.values.tolist())
print("When does distribution code 0 occur? Only when X7 = 0 (no glazing). For X7 > 0, X8 takes codes 1 to 5.")

print("="*60)
print("2. uci-efficiency-geometry-field-reconciliation")
# Q1: 9c6c053b-075a-4f49-ae45-eda77edb0423: Row 2
r2 = rows_dict[2]
x4_pct_x2 = (r2['X4'] / r2['X2']) * 100.0
x3_plus_x4 = r2['X3'] + r2['X4']
diff_x2 = r2['X2'] - x3_plus_x4
print(f"Row 2: X4 as % of X2: {x4_pct_x2:.2f}% ({x4_pct_x2})")
print(f"Row 2: X3 + X4 = {x3_plus_x4}, X2 = {r2['X2']}, below X2 by: {diff_x2} (or {diff_x2:.2f})")
# Q2: a917ea1a-73fa-401d-af5f-dd78aa498f2b: X2 = X3 + 2 * X4
violations = (np.abs(df_wb['X2'] - (df_wb['X3'] + 2 * df_wb['X4'])) > 1e-6).sum()
print(f"Violations of X2 = X3 + 2*X4: {violations}")
# Q3: b31a0aa5-d8f8-4795-a905-f75bf73f9615
for x1, g in df_wb.groupby('X1'):
    print(f"X1={x1}: {g['X2'].nunique()} distinct X2 values: {g['X2'].unique().tolist()}")

print("="*60)
print("3. uci-efficiency-glazing-contrasts")
# Q1: 094b1a00-0341-464e-8bc8-0d46eca99ab5
sub1 = df_wb[(df_wb['X1'] == 0.98) & (df_wb['X6'] == 2)]
m_0 = sub1[sub1['X7'] == 0]['Y1'].mean()
m_10 = sub1[sub1['X7'] == 0.10]['Y1'].mean()
print(f"At X1=0.98, X6=2: mean Y1 for X7=0 is {m_0:.2f}, for X7=0.10 is {m_10:.2f}")
print("Can we call this matched with same glazing-distribution? No, because X7=0 has X8=0 (no glazing), while X7=0.10 has X8 in 1..5.")
# Q2: 24e7193a-c829-4015-bb02-c38a492ab016
sub2 = df_wb[(df_wb['X1'] == 0.74) & (df_wb['X6'] == 2) & (df_wb['X7'] == 0.40)]
min_y2 = sub2['Y2'].min()
min_x8 = sub2[sub2['Y2'] == min_y2]['X8'].tolist()
print(f"Smallest Y2: {min_y2:.2f} at X8 setting(s) {min_x8}")
# Q3: 4bae11fa-4bef-4534-a5a5-710394f85ef1
sub3_10 = df_wb[(df_wb['X1'] == 0.74) & (df_wb['X6'] == 2) & (df_wb['X8'] == 1) & (df_wb['X7'] == 0.10)].iloc[0]
sub3_40 = df_wb[(df_wb['X1'] == 0.74) & (df_wb['X6'] == 2) & (df_wb['X8'] == 1) & (df_wb['X7'] == 0.40)].iloc[0]
y1_10 = sub3_10['Y1']
y1_40 = sub3_40['Y1']
pct_chg = ((y1_40 - y1_10) / y1_10) * 100.0
print(f"Y1 at X7=0.10: {y1_10:.2f}, Y1 at X7=0.40: {y1_40:.2f}, percentage change: {pct_chg:.2f}% (increase: {y1_40 - y1_10:.2f})")

print("="*60)
print("4. uci-efficiency-multiobjective-decisions")
# Q1: 6c3d4728-148b-44cc-b895-0fb0468bddec: Rows 26 and 28
r26 = rows_dict[26]
r28 = rows_dict[28]
print(f"Row 26: Y1={r26['Y1']}, Y2={r26['Y2']}")
print(f"Row 28: Y1={r28['Y1']}, Y2={r28['Y2']}")
# S(alpha) = alpha * Y1 + (1 - alpha) * Y2
# S26 = alpha * Y1_26 + (1 - alpha) * Y2_26
# S28 = alpha * Y1_28 + (1 - alpha) * Y2_28
# S26 = S28 => alpha * (Y1_26 - Y2_26 - Y1_28 + Y2_28) = Y2_28 - Y2_26
# alpha = (Y2_28 - Y2_26) / ((Y1_26 - Y1_28) + (Y2_28 - Y2_26))
alpha_tie = (r28['Y2'] - r26['Y2']) / ((r26['Y1'] - r28['Y1']) + (r28['Y2'] - r26['Y2']))
print(f"Tie at alpha = {alpha_tie:.4f} (rounded {alpha_tie:.2f})")
# For alpha < alpha_tie vs alpha > alpha_tie
s26_0 = r26['Y2']
s28_0 = r28['Y2']
s26_1 = r26['Y1']
s28_1 = r28['Y1']
print(f"At alpha=0: Row 26={s26_0}, Row 28={s28_0} -> Row {'26' if s26_0 < s28_0 else '28'} preferred")
print(f"At alpha=1: Row 26={s26_1}, Row 28={s28_1} -> Row {'26' if s26_1 < s28_1 else '28'} preferred")

# Q2: 7d20894b-e4bc-45eb-8b95-4b6bb4d262f4: Y2 <= 11, smallest Y1
sub_y2_11 = df_wb[df_wb['Y2'] <= 11.0]
min_y1_row = sub_y2_11.sort_values(by='Y1').iloc[0]
print(f"Y2 <= 11 smallest Y1: Row {int(min_y1_row['row'])}, Y1={min_y1_row['Y1']:.2f}, Y2={min_y1_row['Y2']:.2f}")

# Q3: f41b77bf-0b32-4e6b-af44-046948e232d3: Pareto-optimal minimizing both Y1 and Y2
# A row i is dominated if there exists row j such that Y1_j <= Y1_i and Y2_j <= Y2_i and (Y1_j < Y1_i or Y2_j < Y2_i)
pareto_rows = []
for idx_i, row_i in df_wb.iterrows():
    y1_i = row_i['Y1']
    y2_i = row_i['Y2']
    dominated = False
    for idx_j, row_j in df_wb.iterrows():
        if idx_i == idx_j: continue
        y1_j = row_j['Y1']
        y2_j = row_j['Y2']
        if y1_j <= y1_i and y2_j <= y2_i and (y1_j < y1_i or y2_j < y2_i):
            dominated = True
            break
    if not dominated:
        pareto_rows.append(row_i)

df_pareto = pd.DataFrame(pareto_rows)
print(f"Total Pareto-optimal rows: {len(df_pareto)}")
for _, pr in df_pareto.sort_values(by='Y1').iterrows():
    print(f"  Row {int(pr['row'])}: Y1={pr['Y1']}, Y2={pr['Y2']}")

print("="*60)
print("5. uci-efficiency-orientation-screening")
# Q1: 53989afc-5210-405f-98ae-3e289be5c5d2: X1=0.98, X7=0.40, X8=1 spread in Y1 across orientations
sub_orient = df_wb[(df_wb['X1'] == 0.98) & (df_wb['X7'] == 0.40) & (df_wb['X8'] == 1)]
print("sub_orient across X6:\n", sub_orient[['X6', 'Y1', 'Y2']])
spread_y1 = sub_orient['Y1'].max() - sub_orient['Y1'].min()
print(f"Spread between largest and smallest Y1: {spread_y1:.4f} (rounded {spread_y1:.2f})")

# Q2: 5d8c502c-b3a1-44f8-b688-79c0a144fa72: S = (Y1 + Y2) / 2
sub_orient['S'] = (sub_orient['Y1'] + sub_orient['Y2']) / 2.0
min_s = sub_orient['S'].min()
min_s_orient = sub_orient[sub_orient['S'] == min_s]['X6'].tolist()
print(f"Min score S={min_s:.4f} (rounded {min_s:.2f}) at orientation X6={min_s_orient}")

# Q3: 70c7007e-b1f6-4bc1-8f1b-d194678c3797: X1=0.74, X7=0, X8=0
sub_base = df_wb[(df_wb['X1'] == 0.74) & (df_wb['X7'] == 0) & (df_wb['X8'] == 0)]
print("sub_base across X6:\n", sub_base[['X6', 'Y1', 'Y2']])
min_y1 = sub_base['Y1'].min()
min_y1_x6 = sub_base[sub_base['Y1'] == min_y1]['X6'].tolist()
min_y2 = sub_base['Y2'].min()
min_y2_x6 = sub_base[sub_base['Y2'] == min_y2]['X6'].tolist()
print(f"Lowest Y1: {min_y1:.2f} at X6={min_y1_x6}, Lowest Y2: {min_y2:.2f} at X6={min_y2_x6}")

print("="*60)
print("6. uci-efficiency-source-concordance-and-provenance")
# Q1: 1dcc2703-7442-4618-9ae2-35d2a178236c: join by 8 features
features = ['X1', 'X2', 'X3', 'X4', 'X5', 'X6', 'X7', 'X8']
# Check matching
merged = pd.merge(df_wb, df_csv, on=features, suffixes=('_wb', '_csv'))
print(f"Matched feature tuples: {len(merged)}")
diff_y1 = (np.abs(merged['Y1_wb'] - merged['Y1_csv']) > 1e-10).sum()
diff_y2 = (np.abs(merged['Y2_wb'] - merged['Y2_csv']) > 1e-10).sum()
print(f"Y1 cells differing by > 1e-10: {diff_y1}, Y2 cells differing by > 1e-10: {diff_y2}")

# Q2: c249ed1f-b670-43f2-8f39-99509c9e9d5c: Check cell I32 against Y1 in CSV
# Cell I32 is physical row 32, column I (Y1)
cell_i32 = ws['I32'].value
r32_wb = rows_dict[32]
# Find matching row in CSV with same 8 features
match_csv = df_csv
for f in features:
    match_csv = match_csv[np.isclose(match_csv[f], r32_wb[f])]
csv_y1 = match_csv['Y1'].iloc[0]
diff_i32 = abs(cell_i32 - csv_y1)
print(f"Cell I32 in workbook: {cell_i32}, CSV Y1: {csv_y1}, difference: {diff_i32:.6f}")

# Q3: cea935a4-3a8d-44ad-b69e-ab35ab12b091: Do catalogue variable definitions establish annual kWh/m2?
with open(meta_path) as f:
    meta_json = json.load(f)
print("Variables units in metadata:", [v.get('units') for v in meta_json['data']['variables']])

print("="*60)
print("7. uci-efficiency-summaries-and-denominators")
# Q1: 3f9efa94-f7dc-4535-a916-a471b9e420dd: Sum 768 Y1 values
sum_y1 = df_wb['Y1'].sum()
print(f"Sum of all 768 Y1 values: {sum_y1:.2f}")
# Q2: ab07606c-d3df-459f-923c-68d87fce8ad4: mean Y1 for X5=3.5 vs X5=7
g_35 = df_wb[df_wb['X5'] == 3.5]
g_70 = df_wb[df_wb['X5'] == 7.0]
print(f"X5=3.5: mean Y1 = {g_35['Y1'].mean():.2f}, count = {len(g_35)}")
print(f"X5=7.0: mean Y1 = {g_70['Y1'].mean():.2f}, count = {len(g_70)}")
# Q3: bdc783c6-9203-4428-ba01-614ebe7c1070: tabulated Y1 > Y2 count and pct
y1_gt_y2 = (df_wb['Y1'] > df_wb['Y2']).sum()
pct_y1_gt_y2 = (y1_gt_y2 / len(df_wb)) * 100.0
print(f"Configurations where Y1 > Y2: {y1_gt_y2} / {len(df_wb)} ({pct_y1_gt_y2:.2f}%)")

print("="*60)
print("8. uci-efficiency-workbook-coverage")
# Q1: b4bd486a-4813-43d8-a17a-c07ad0ca9757: missing cells in A2:J769
missing_table = df_wb.isna().sum().sum()
print(f"Missing cells in A2:J769: {missing_table}")
# Q2: c40b8c03-8bb6-4e5a-bc52-ae6deffd25e3: Which worksheet actually contains data
print(f"Sheet containing data: 'Φύλλο1', nonempty samples: 768, data columns: 10 (A to J)")
# Q3: f73f91fd-304f-443f-a1bb-34e790d015d5: group by geometric features X1..X5
geom_features = ['X1', 'X2', 'X3', 'X4', 'X5']
geom_grps = df_wb.groupby(geom_features)
print(f"Distinct geometric templates (X1..X5): {len(geom_grps)}")
counts_per_template = [len(g) for _, g in geom_grps]
print(f"Configurations per template: {set(counts_per_template)} (all templates have {counts_per_template[0]} configurations)")
