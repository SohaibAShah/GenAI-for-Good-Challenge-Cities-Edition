import openpyxl

wb_ew = openpyxl.load_workbook("sources/SRC_7b50b79b250d__Consumption_headline_EW_2024.xlsx", data_only=True)
sheet_t2 = wb_ew["Table_2"]

for r in [7, 27]:
    vals = [f"C{c}:{sheet_t2.cell(r, c).value}" for c in range(1, 15) if sheet_t2.cell(r, c).value is not None]
    print(f"\nRow {r}:")
    print(" | ".join(vals))
