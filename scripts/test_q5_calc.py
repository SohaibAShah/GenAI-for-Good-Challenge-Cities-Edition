#!/usr/bin/env python3
import pandas as pd
from pathlib import Path

csv_path = Path("/home/syed/PhD/Zindigi_Cities/sources/SRC_5b6ce878f23c__trees-dataset-2026-06-23.csv")
df = pd.read_csv(csv_path)

row = df[df["reference"] == "TPO453"].iloc[0]
made_date = pd.to_datetime(row["made_date"])
conf_date = pd.to_datetime(row["confirmed_date"])
elapsed = (conf_date - made_date).days

print("TPO453:")
print(f"  Made: {made_date.strftime('%d %B %Y')}")
print(f"  Confirmed: {conf_date.strftime('%d %B %Y')}")
print(f"  Elapsed days: {elapsed}")
