import pandas as pd

print("--- GRDF d760112284e3 ---")
df1 = pd.read_csv("sources/SRC_d760112284e3__records.csv", sep=None, engine='python', nrows=5)
print(df1.columns)
print(df1.head(2))

print("\n--- GRDF 2c622d61f6e8 ---")
df2 = pd.read_csv("sources/SRC_2c622d61f6e8__records.csv", sep=None, engine='python', nrows=5)
print(df2.columns)
print(df2.head(2))

print("\n--- NEED EW xlsx sheets ---")
excel_ew = pd.ExcelFile("sources/SRC_7b50b79b250d__Consumption_headline_EW_2024.xlsx")
print(excel_ew.sheet_names)

print("\n--- NEED Scotland xlsx sheets ---")
excel_scot = pd.ExcelFile("sources/SRC_86a14458ffab__Consumption_headline_Scotland_2024.xlsx")
print(excel_scot.sheet_names)
