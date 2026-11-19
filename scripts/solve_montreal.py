import pandas as pd
import numpy as np
import pypdf

current_path = "sources/SRC_0de361fa3c73__current.csv"
north_path = "sources/SRC_ed743ed98277__north.csv"
history_path = "sources/SRC_6df6aac073d6__history.csv"
coverage_path = "sources/SRC_802b7f615d88__coverage.csv"
outremont_path = "sources/SRC_18ad7d6486a3__outremont.csv"
pdf_path = "sources/SRC_38ac8a9325e9__dictionary.pdf"

print("--- Inspecting dictionary.pdf ---")
reader = pypdf.PdfReader(pdf_path)
print(f"Num pages: {len(reader.pages)}")
pdf_text = "\n".join([page.extract_text() for page in reader.pages])
print(pdf_text[:1500])

print("\n--- Inspecting coverage.csv ---")
df_cov = pd.read_csv(coverage_path)
print(df_cov.head(25))

print("\n--- Inspecting current.csv (consolidated) ---")
df_curr = pd.read_csv(current_path, low_memory=False)
print("Current shape:", df_curr.shape)
print("Current columns:", df_curr.columns.tolist())

# Q1 in consolidated-inventory-quality:
# 283d15fb: how many rows are street trees and how many are off-street? Include total.
# Let's check columns for street vs off-street or INV_TYPE
print("INV_TYPE counts in current:\n", df_curr["INV_TYPE"].value_counts(dropna=False))

# Q2 in consolidated-inventory-quality:
# 73266d38: How many blank diameters and values at or below zero in consolidated?
# Diameter column name:
dhp_col = [c for c in df_curr.columns if "dhp" in c.lower() or "diam" in c.lower()][0]
print("DHP col:", dhp_col)
dhp_blank = df_curr[dhp_col].isna().sum()
dhp_num = pd.to_numeric(df_curr[dhp_col], errors="coerce")
dhp_le_zero = (dhp_num <= 0).sum()
print(f"DHP blank: {dhp_blank}, DHP <= 0: {dhp_le_zero}")

# Q3 in consolidated-inventory-quality:
# 74b88ae4: Does pair INV_TYPE and EMP_NO identify one row? Check duplicates:
dups_inv_emp = df_curr.duplicated(subset=["INV_TYPE", "EMP_NO"]).sum()
print(f"Duplicates on INV_TYPE + EMP_NO: {dups_inv_emp}")

# Q4 in consolidated-inventory-quality:
# d9a580f4: Are LaSalle and Saint-Laurent borough codes present in consolidated CSV?
# Let's check borough columns
arr_col = [c for c in df_curr.columns if "arr" in c.lower() or "bor" in c.lower() or "code" in c.lower()]
print("Borough columns:", arr_col)
for c in arr_col:
    print(c, df_curr[c].unique()[:20])

print("\n--- Inspecting north.csv ---")
df_north = pd.read_csv(north_path, low_memory=False)
print("North shape:", df_north.shape)
print("North columns:", df_north.columns.tolist())

# Q1 in montreal-nord:
# 238b8e38: distinct Essence_Latin labels in Montréal-Nord, SANS REMPLACEMENT
print("North Essence_Latin unique count:", df_north["Essence_Latin"].nunique())
print("Top 10 Essence_Latin:\n", df_north["Essence_Latin"].value_counts().head(10))

# Q2 in montreal-nord:
# 458438b2: how many rows, distinct Arrond/Invent/No_empl combinations
north_rows = len(df_north)
north_comb = df_north.drop_duplicates(subset=["Arrond", "Invent", "No_empl"])
print(f"North rows: {north_rows}, distinct Arrond/Invent/No_empl: {len(north_comb)}")

# Q3 in montreal-nord:
# 4997f6a7: missing measurements in Montréal-Nord: DHP blank, DHP <= 0
north_dhp_col = [c for c in df_north.columns if "dhp" in c.lower()][0]
north_dhp_blank = df_north[north_dhp_col].isna().sum()
north_dhp_num = pd.to_numeric(df_north[north_dhp_col], errors="coerce")
north_dhp_le_zero = (north_dhp_num <= 0).sum()
print(f"North DHP col: {north_dhp_col}, blank: {north_dhp_blank}, <= 0: {north_dhp_le_zero}")

# Q4 in montreal-nord:
# 7278acdc: coordinates in north.csv
coord_cols = [c for c in df_north.columns if "coord" in c.lower() or "x" in c.lower() or "y" in c.lower() or "lat" in c.lower() or "long" in c.lower()]
print("North coordinate cols:", coord_cols)
for c in coord_cols:
    print(c, df_north[c].head())

print("\n--- Inspecting history.csv ---")
df_hist = pd.read_csv(history_path, low_memory=False)
print("History shape:", df_hist.shape)
print("History columns:", df_hist.columns.tolist())

# Q3 in measurement-history-and-identity:
# 91aa028e: how many measurements and distinct RAD_TYPE/RAD_EMP_NO pairs?
hist_measurements = len(df_hist)
hist_pairs = df_hist.drop_duplicates(subset=["RAD_TYPE", "RAD_EMP_NO"])
print(f"History measurements: {hist_measurements}, distinct RAD_TYPE/RAD_EMP_NO: {len(hist_pairs)}")

# Q4 in measurement-history-and-identity:
# ab426c4d: how many history measurements have DHP <= 0?
hist_dhp_col = [c for c in df_hist.columns if "dhp" in c.lower()][0]
hist_dhp_num = pd.to_numeric(df_hist[hist_dhp_col], errors="coerce")
hist_dhp_le_zero = (hist_dhp_num <= 0).sum()
print(f"History DHP <= 0: {hist_dhp_le_zero}")
