import openpyxl
import pandas as pd

fname = "sources/SRC_2c00a653a45a__electricity-use-ethekwini.xlsx"
wb = openpyxl.load_workbook(fname, data_only=True)
print("Durban sheets:", wb.sheetnames)
sheet = wb.active
for r in range(1, 30):
    vals = [sheet.cell(r, c).value for c in range(1, 10)]
    if any(v is not None for v in vals):
        print(f"Row {r:2d}: {[v for v in vals if v is not None]}")
