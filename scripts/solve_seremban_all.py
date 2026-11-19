#!/usr/bin/env python3
import zipfile
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
zip_a = PROJECT_ROOT / "sources/SRC_625739440a7f__seremban_a.zip"
zip_b = PROJECT_ROOT / "sources/SRC_e4d02c4824ef__seremban_b.zip"

def read_gtfs(zip_path):
    tables = {}
    with zipfile.ZipFile(zip_path, 'r') as z:
        for name in z.namelist():
            if name.endswith('.txt'):
                with z.open(name) as f:
                    tables[name] = pd.read_csv(f)
    return tables

ta = read_gtfs(zip_a)
tb = read_gtfs(zip_b)

print("trips.txt columns in A:", list(ta['trips.txt'].columns))
print("stops.txt columns in A:", list(ta['stops.txt'].columns))
print("routes.txt columns in A:", list(ta['routes.txt'].columns))
print("stop_times.txt columns in A:", list(ta['stop_times.txt'].columns))

# Q2: N50 vs N52 from Terminal One after 08:10 to Nilai Sentral
def get_departures(tables, route_ids):
    routes = tables['routes.txt']
    r_match = routes[routes['route_id'].isin(route_ids) | routes['route_short_name'].isin(route_ids)]
    trips = tables['trips.txt']
    r_trips = trips[trips['route_id'].isin(r_match['route_id'])]
    st = tables['stop_times.txt']
    stops = tables['stops.txt']
    
    merged = st.merge(r_trips, on='trip_id').merge(r_match, on='route_id').merge(stops, on='stop_id')
    return merged

m_a = get_departures(ta, ['N50', 'N52'])
term_stops = m_a[m_a['stop_name'].str.contains('TERMINAL ONE', case=False)]['stop_id'].unique()
nilai_stops = m_a[m_a['stop_name'].str.contains('NILAI SENTRAL', case=False)]['stop_id'].unique()

print("Terminal One stop IDs:", term_stops)
print("Nilai Sentral stop IDs:", nilai_stops)

results = []
for tid, group in m_a.groupby('trip_id'):
    g_term = group[group['stop_id'].isin(term_stops)]
    g_nilai = group[group['stop_id'].isin(nilai_stops)]
    if len(g_term) > 0 and len(g_nilai) > 0:
        dep_idx = g_term['stop_sequence'].iloc[0]
        arr_idx = g_nilai['stop_sequence'].iloc[0]
        if dep_idx < arr_idx: # traveling from Term 1 to Nilai
            dep_time = g_term['departure_time'].iloc[0]
            arr_time = g_nilai['arrival_time'].iloc[0]
            r_id = group['route_id'].iloc[0]
            results.append({'trip_id': tid, 'route_id': r_id, 'dep': dep_time, 'arr': arr_time})

df_res = pd.DataFrame(results).sort_values('dep')
print("\nTrips from Terminal One to Nilai Sentral:")
print(df_res)
print("\nTrips departing Terminal One >= 08:10:")
print(df_res[df_res['dep'] >= '08:10:00'])

print("\n--- Q4: N57 departures from Nilai Sentral to airport (07:00 to 09:00) ---")
m_n57 = get_departures(ta, ['N57'])
print("N57 stops:", m_n57[['stop_id', 'stop_name']].drop_duplicates())

n57_res = []
# airport is KLIA / KLIA2
for tid, group in m_n57.groupby('trip_id'):
    g_nilai = group[group['stop_name'].str.contains('NILAI SENTRAL', case=False)]
    g_klia = group[group['stop_name'].str.contains('KLIA', case=False)]
    if len(g_nilai) > 0 and len(g_klia) > 0:
        dep_idx = g_nilai['stop_sequence'].iloc[0]
        arr_idx = g_klia['stop_sequence'].iloc[0]
        if dep_idx < arr_idx:
            n57_res.append({'trip_id': tid, 'dep_nilai': g_nilai['departure_time'].iloc[0], 'arr_klia': g_klia['arrival_time'].iloc[0]})

df_n57 = pd.DataFrame(n57_res).drop_duplicates().sort_values('dep_nilai')
print("All N57 trips from Nilai Sentral to KLIA:")
print(df_n57)
print("\nBetween 07:00 and 09:00:")
print(df_n57[(df_n57['dep_nilai'] >= '07:00:00') & (df_n57['dep_nilai'] < '09:00:00')])

print("\n--- Q8: First and last scheduled departures from Nilai Sentral to KLIA2 ---")
print("First departure:", df_n57['dep_nilai'].min())
print("Last departure:", df_n57['dep_nilai'].max())

print("\n--- Q5: Wheelchair columns ---")
for tname, t in [('A', ta), ('B', tb)]:
    for tbl, df_tbl in t.items():
        wc = [c for c in df_tbl.columns if 'wheelchair' in c.lower()]
        if wc:
            print(f"{tname} {tbl}: {wc}")
print("If no wheelchair columns exist in any table, accessibility cannot be promised/verified.")

print("\n--- Q6: Fares ---")
print("Fare files in A:", [k for k in ta.keys() if 'fare' in k])
print("Fare files in B:", [k for k in tb.keys() if 'fare' in k])

print("\n--- Q7: Calendar ---")
print("Calendar A:")
print(ta['calendar.txt'])
print("Calendar dates in A:", 'calendar_dates.txt' in ta)
