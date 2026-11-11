#!/usr/bin/env python3
import openpyxl
from pathlib import Path

path = Path("/home/syed/PhD/Zindigi_Cities/sources/SRC_d0ba40e73d2c__Paakaupunkiseudun_energiankulutus_1990_ja_2000-2024.xlsx")
wb = openpyxl.load_workbook(path, data_only=True)
sheet = wb["Tulokset"]

# Helsinki:
# Row 22 is Helsinki total, Row 24 is Helsinki residential
hel_tot = sheet["AA22"].value
hel_res = sheet["AA24"].value
hel_share = (hel_res / hel_tot) * 100

# Espoo:
# Row 35 is Espoo total, Row 37 is Espoo residential
esp_tot = sheet["AA35"].value
esp_res = sheet["AA37"].value
esp_share = (esp_res / esp_tot) * 100

diff = esp_share - hel_share

print(f"Helsinki share: {hel_share:.2f}% (cell AA24 / AA22: {hel_res} / {hel_tot})")
print(f"Espoo share:    {esp_share:.2f}% (cell AA37 / AA35: {esp_res} / {esp_tot})")
print(f"Espoo higher by: {diff:.2f} percentage points")
