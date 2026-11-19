import openpyxl
import pandas as pd

fname = "sources/SRC_2c00a653a45a__electricity-use-ethekwini.xlsx"
wb = openpyxl.load_workbook(fname, data_only=True)
sheet = wb.active
rows = []
for r in range(2, 45):
    vals = [sheet.cell(r, c).value for c in range(1, 10)]
    if any(v is not None for v in vals):
        rows.append(vals)

df_durban = pd.DataFrame(rows, columns=['Year', 'Max_kVA', 'Growth_kVA', 'Sold_kWh', 'Growth_Sold', 'Purchased_kWh', 'Growth_Purchased', 'Loss_Pct', 'Power_Factor'])
print(df_durban[['Year', 'Sold_kWh', 'Purchased_kWh', 'Loss_Pct', 'Growth_Sold', 'Growth_Purchased']].to_string())
