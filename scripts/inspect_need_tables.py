import openpyxl
import pandas as pd

wb_ew = openpyxl.load_workbook("sources/SRC_7b50b79b250d__Consumption_headline_EW_2024.xlsx", data_only=True)
print("EW Sheets:", wb_ew.sheetnames)

# Inspect Table_1 and Table_2
for sname in ["Table_1", "Table_2", "Table_3", "Notes"]:
    if sname in wb_ew.sheetnames:
        sheet = wb_ew[sname]
        print(f"\n--- {sname} (first 15 rows) ---")
        for r in range(1, 16):
            row_vals = [sheet.cell(r, c).value for c in range(1, 10)]
            if any(v is not None for v in row_vals):
                print(f"Row {r:2d}: {[v for v in row_vals if v is not None][:6]}")
