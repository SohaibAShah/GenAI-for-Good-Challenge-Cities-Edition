#!/usr/bin/env python3
import openpyxl
from pathlib import Path

path = Path("/home/syed/PhD/Zindigi_Cities/sources/SRC_d0ba40e73d2c__Paakaupunkiseudun_energiankulutus_1990_ja_2000-2024.xlsx")
wb = openpyxl.load_workbook(path, data_only=True)
sheet = wb["Tulokset"]

# Read cells mentioned in gold evidence: Z9, AA9, Z11, AA11
val_z9 = sheet["Z9"].value
val_aa9 = sheet["AA9"].value
diff_9 = val_aa9 - val_z9
pct_9 = (diff_9 / val_z9) * 100

val_z11 = sheet["Z11"].value
val_aa11 = sheet["AA11"].value
diff_11 = val_aa11 - val_z11

print(f"Row 9 (Total consumption):")
print(f"  2023 (Z9): {val_z9}")
print(f"  2024 (AA9): {val_aa9}")
print(f"  Difference: {diff_9:.2f} GWh")
print(f"  Percent: {pct_9:.2f}%")

print(f"\nRow 11 (Residential consumption):")
print(f"  2023 (Z11): {val_z11}")
print(f"  2024 (AA11): {val_aa11}")
print(f"  Difference: {diff_11:.2f} GWh")
