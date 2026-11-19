import zipfile
import pandas as pd

with zipfile.ZipFile("sources/SRC_e4d02c4824ef__seremban_b.zip", 'r') as z:
    stops = pd.read_csv(z.open("stops.txt"))
    routes = pd.read_csv(z.open("routes.txt"))
    trips = pd.read_csv(z.open("trips.txt"))
    stop_times = pd.read_csv(z.open("stop_times.txt"))

    tpd_stops = stops[stops['stop_id'].str.startswith('TPD_')]['stop_id'].tolist()
    t1_stops = stops[stops['stop_id'].str.startswith('T1_')]['stop_id'].tolist()
    print("TPD stops:", tpd_stops)

    tpd_st = stop_times[stop_times['stop_id'].isin(tpd_stops)]
    t1_st = stop_times[stop_times['stop_id'].isin(t1_stops)]

    m = tpd_st.merge(t1_st, on='trip_id', suffixes=('_tpd', '_t1'))
    valid = m[m['stop_sequence_tpd'] < m['stop_sequence_t1']].copy()
    valid = valid.merge(trips[['trip_id', 'route_id']], on='trip_id')
    valid = valid.merge(routes[['route_id', 'route_short_name', 'route_long_name']], on='route_id')

    after_725 = valid[valid['departure_time_tpd'] >= '07:25:00'].sort_values('arrival_time_t1')
    print("Trips departing after 07:25:\n", after_725[['departure_time_tpd', 'arrival_time_t1', 'route_short_name', 'route_long_name']].head(10))
