import openpyxl

wb_ew = openpyxl.load_workbook("sources/SRC_7b50b79b250d__Consumption_headline_EW_2024.xlsx", data_only=True)
contents = wb_ew["Contents"]
for r in range(1, 45):
    vals = [contents.cell(r, c).value for c in range(1, 5)]
    if any(v is not None for v in vals):
        print(f"Row {r:2d}: {[v for v in vals if v is not None]}")
