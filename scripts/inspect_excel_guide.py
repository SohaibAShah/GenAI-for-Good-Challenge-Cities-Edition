import pandas as pd

excel_fn = "sources/SRC_f52a2b9b119f__dft-road-casualty-statistics-road-safety-open-dataset-data-guide-2025.xlsx"
xl = pd.ExcelFile(excel_fn)
print("Sheet names:", xl.sheet_names)

for s in xl.sheet_names[:5]:
    df_s = pd.read_excel(excel_fn, sheet_name=s)
    print(f"\n--- Sheet: {s} ({len(df_s)} rows) ---")
    print(df_s.head(5))
