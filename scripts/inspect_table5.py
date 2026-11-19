import openpyxl

wb_ew = openpyxl.load_workbook("sources/SRC_7b50b79b250d__Consumption_headline_EW_2024.xlsx", data_only=True)
sheet_t5 = wb_ew["Table_5"]

print("--- Table 5 Layout ---")
for r in range(1, 28):
    row_vals = [sheet_t5.cell(r, c).value for c in range(1, 35)]
    non_null = [(c, v) for c, v in enumerate(row_vals, 1) if v is not None]
    if non_null:
        print(f"Row {r:2d}: {non_null[:8]}")
