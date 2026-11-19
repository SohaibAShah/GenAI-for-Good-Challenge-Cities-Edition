import openpyxl

wb_scot = openpyxl.load_workbook("sources/SRC_86a14458ffab__Consumption_headline_Scotland_2024.xlsx", data_only=True)
sheet_t3 = wb_scot["Table_3"]

for r in [6, 7, 21]:
    vals = [f"C{c}:{sheet_t3.cell(r, c).value}" for c in range(1, 40) if sheet_t3.cell(r, c).value is not None]
    print(f"\nRow {r}:")
    print(" | ".join(vals))
