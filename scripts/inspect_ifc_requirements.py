import openpyxl
from pathlib import Path

wb = openpyxl.load_workbook("sources/SRC_2b362a842800__Lisa-1-UBN-hoonete-andmesisu-nouded.xlsx", data_only=True)
print("Sheet names:", wb.sheetnames)

for sname in wb.sheetnames:
    ws = wb[sname]
    print(f"\n--- Sheet: {sname} (max row: {ws.max_row}, max col: {ws.max_column}) ---")
    for r in range(1, min(ws.max_row+1, 20)):
        row_vals = [str(ws.cell(r, c).value) for c in range(1, min(ws.max_column+1, 10)) if ws.cell(r, c).value is not None]
        if any(any(k in v.lower() for k in ['pindala', 'netfloorarea', 'heated', 'köetav', '119', '115_kategooria', 'category']) for v in row_vals):
            print(f"Row {r}: {row_vals}")
