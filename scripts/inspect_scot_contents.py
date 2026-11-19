import openpyxl

wb_scot = openpyxl.load_workbook("sources/SRC_86a14458ffab__Consumption_headline_Scotland_2024.xlsx", data_only=True)
contents = wb_scot["Contents"]
for r in range(1, 25):
    vals = [contents.cell(r, c).value for c in range(1, 5)]
    if any(v is not None for v in vals):
        print(f"Row {r:2d}: {[v for v in vals if v is not None]}")
