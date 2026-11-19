import openpyxl

wb_scot = openpyxl.load_workbook("sources/SRC_86a14458ffab__Consumption_headline_Scotland_2024.xlsx", data_only=True)
sheet_t5 = wb_scot["Table_5"]

for r in [6, 7, len(list(sheet_t5.rows))]:
    vals = [f"C{c}:{sheet_t5.cell(r, c).value}" for c in range(1, 40) if sheet_t5.cell(r, c).value is not None]
    print(f"\nRow {r}:")
    print(" | ".join(vals))
