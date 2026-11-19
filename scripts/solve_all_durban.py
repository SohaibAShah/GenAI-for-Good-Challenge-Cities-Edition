import pandas as pd
import openpyxl
import json

fbe_wb = openpyxl.load_workbook("sources/SRC_023c01f251ef__annual-free-basic-electricity-claims.xlsx", data_only=True)
elec_wb = openpyxl.load_workbook("sources/SRC_2c00a653a45a__electricity-use-ethekwini.xlsx", data_only=True)

with open("sources/SRC_e7bcea2ef31f__CatalogueRecord.json") as f:
    cat_record = json.load(f)

print("FBE sheets:", fbe_wb.sheetnames)
print("Electricity sheets:", elec_wb.sheetnames)

# Inspect FBE sheet
ws_fbe = fbe_wb.active
fbe_data = []
for r in range(1, ws_fbe.max_row+1):
    vals = [ws_fbe.cell(r, c).value for c in range(1, ws_fbe.max_column+1)]
    if any(v is not None for v in vals):
        fbe_data.append((r, vals))

print("\n--- FBE Data ---")
for r, vals in fbe_data:
    print(f"Row {r}: {vals}")

# Inspect Electricity sheet
ws_elec = elec_wb.active
elec_data = []
for r in range(1, ws_elec.max_row+1):
    vals = [ws_elec.cell(r, c).value for c in range(1, ws_elec.max_column+1)]
    if any(v is not None for v in vals):
        elec_data.append((r, vals))

print(f"\n--- Electricity Data (total nonempty rows: {len(elec_data)}) ---")
for r, vals in elec_data[:10]:
    print(f"Row {r}: {vals}")
print("...")
for r, vals in elec_data[-5:]:
    print(f"Row {r}: {vals}")

# Inspect CatalogueRecord.json
print("\n--- Catalogue Record Notes / Description ---")
print(cat_record.get('notes', cat_record.get('result', {}).get('notes', '')))
