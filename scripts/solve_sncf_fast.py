import pandas as pd
import json
import re

print("="*60)
print("1. MASSIAC - BLESLE SATURDAY HOURS")
df_hours = pd.read_csv("sources/SRC_fe5a1ab1b0b3__station-hours.csv", sep=";")
massiac = df_hours[df_hours['Gare'] == 'Massiac - Blesle']
samedi = massiac[massiac['Jour de la semaine'] == 'Samedi'].iloc[0]
normal = samedi['Horaire en jour normal']
ferie = samedi['Horaire en jour férié']
print(f"Samedi normal: {normal}")
print(f"Samedi ferie: {ferie}")

def parse_intervals(s):
    total_min = 0
    intervals = []
    for part in re.findall(r'(\d{2}:\d{2})-(\d{2}:\d{2})', str(s)):
        h1, m1 = map(int, part[0].split(':'))
        h2, m2 = map(int, part[1].split(':'))
        mins = (h2 * 60 + m2) - (h1 * 60 + m1)
        total_min += mins
        intervals.append(f"{part[0]}-{part[1]} ({mins} min)")
    return total_min, intervals

n_min, n_ints = parse_intervals(normal)
f_min, f_ints = parse_intervals(ferie)
diff_min = abs(n_min - f_min)
diff_hours = diff_min / 60.0
print(f"Normal total: {n_min} min ({n_min/60:.2f} h): {n_ints}")
print(f"Ferie total: {f_min} min ({f_min/60:.2f} h): {f_ints}")
print(f"Difference: {diff_min} min ({diff_hours:.2f} h)")

print("\n" + "="*60)
print("2. PASSENGER STATIONS CSV VS NETEX 20261102 XML")
stations_csv = pd.read_csv("sources/SRC_300616157ffd__passenger-stations.csv", sep=";")
csv_guids = set(stations_csv['Id_Gare'].dropna().str.strip().str.lower())
print(f"Total CSV GUIDs: {len(csv_guids)}")

with open("sources/SRC_ab3be2a176cc__NeTEx_20261102.xml", "r", encoding="utf-8", errors="ignore") as f:
    xml_new_text = f.read()

xml_guids = set(re.findall(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', xml_new_text.lower()))
print(f"Total UUID patterns in XML: {len(xml_guids)}")

shared = csv_guids.intersection(xml_guids)
only_csv = csv_guids - xml_guids
print(f"Shared GUIDs: {len(shared)}")
print(f"Only in CSV: {len(only_csv)}")

# How many StopPlace in XML?
# StopPlace tags
stop_places = re.findall(r'<StopPlace[^>]*\bid="([^"]+)"', xml_new_text)
print(f"Total StopPlaces in XML: {len(stop_places)}")

# StopPlace IDs structure
sp_guids = set()
for sp in stop_places:
    m = re.findall(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}', sp.lower())
    for g in m:
        sp_guids.add(g)

if sp_guids:
    print(f"StopPlace explicit GUIDs: {len(sp_guids)}")
    print(f"Shared StopPlace GUIDs: {len(csv_guids.intersection(sp_guids))}")

print("\n" + "="*60)
print("3. MAGENTA CONFLICTING STATUS")
df_status = pd.read_csv("sources/SRC_5195dc68e716__equipment-status.csv", sep=";")
mag_status = df_status[df_status['Nom de l\'équipement'].astype(str).str.contains("1013 ASA5", case=False, na=False)]
print("1013 ASA5 in status CSV:")
print(mag_status[['Nom de l\'équipement', 'Etat de fonctionnement']])

print("\n" + "="*60)
print("4. EQUIPMENT BETWEEN 20261018 AND 20261102")
with open("sources/SRC_6afa987dea8c__NeTEx_20261018.xml", "r", encoding="utf-8", errors="ignore") as f:
    xml_old_text = f.read()

eq_old = set(re.findall(r'<[A-Za-z0-9_]*(?:Lift|Escalator|Equipment)[^>]*\bid="([^"]+)"', xml_old_text))
eq_new = set(re.findall(r'<[A-Za-z0-9_]*(?:Lift|Escalator|Equipment)[^>]*\bid="([^"]+)"', xml_new_text))
print(f"Old equipment: {len(eq_old)}, New equipment: {len(eq_new)}")
added = eq_new - eq_old
removed = eq_old - eq_new
print(f"Added: {len(added)}, Disappeared: {len(removed)}, Net change: {len(eq_new) - len(eq_old)}")

print("\n" + "="*60)
print("5. MAGENTA ROUTE GUARANTEE")
# Magenta station equipment in status CSV:
# Find Magenta Id_Gare
mag_csv = stations_csv[stations_csv['Nom_Gare'].str.contains("Magenta", case=False, na=False)]
print("Magenta in stations CSV:")
print(mag_csv[['Nom_Gare', 'Id_Gare', 'Code_UIC']])
mag_gid = mag_csv.iloc[0]['Id_Gare']
mag_eq = df_status[df_status['Id_Gare'] == mag_gid]
print(f"Total equipment for Magenta in status CSV: {len(mag_eq)}")
print(mag_eq['Etat de fonctionnement'].value_counts())
broken = mag_eq[mag_eq['Etat de fonctionnement'] != 'OK']
print(f"Broken / not OK equipment at Magenta: {len(broken)}")
for _, r in broken.iterrows():
    print(f"  {r['Nom de l\'équipement']}: {r['Etat de fonctionnement']} ({r['Localisation']})")
