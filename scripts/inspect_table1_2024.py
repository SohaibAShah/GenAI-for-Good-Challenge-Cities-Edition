import openpyxl

wb_ew = openpyxl.load_workbook("sources/SRC_7b50b79b250d__Consumption_headline_EW_2024.xlsx", data_only=True)
sheet_t1 = wb_ew["Table_1"]

for r in [6, 7, 27]:
    vals = [f"C{c}:{sheet_t1.cell(r, c).value}" for c in range(1, 40) if sheet_t1.cell(r, c).value is not None]
    print(f"\nRow {r}:")
    print(" | ".join(vals))
