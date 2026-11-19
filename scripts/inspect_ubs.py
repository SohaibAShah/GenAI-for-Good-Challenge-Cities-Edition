import pandas as pd
import openpyxl

csv_path = "sources/SRC_e962e3fc4df4__urban_building_stock_datasets_21022024.csv"
excel_path = "sources/SRC_89ab1f7a4441__ReadMe_21022024.xlsx"

df = pd.read_csv(csv_path, nrows=5)
print("CSV columns:", df.columns.tolist())
print(f"Total rows in sample: {len(df)}")

wb = openpyxl.load_workbook(excel_path)
print("Workbook sheets:", wb.sheetnames)
sheet = wb.active
for r in range(1, 30):
    vals = [sheet.cell(r, c).value for c in range(1, 10)]
    if any(vals):
        print(f"Row {r}:", [v for v in vals if v is not None])
