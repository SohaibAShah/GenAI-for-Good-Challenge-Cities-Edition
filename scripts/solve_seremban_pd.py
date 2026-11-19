import zipfile
import pandas as pd
import io

print("Inspecting Seremban GTFS for Port Dickson to Terminal One...")
for zip_path in ["sources/SRC_625739440a7f__seremban_a.zip", "sources/SRC_e4d02c4824ef__seremban_b.zip"]:
    with zipfile.ZipFile(zip_path, 'r') as z:
        print(f"\n--- {zip_path} ---")
        stops = pd.read_csv(z.open("stops.txt"))
        routes = pd.read_csv(z.open("routes.txt"))
        trips = pd.read_csv(z.open("trips.txt"))
        stop_times = pd.read_csv(z.open("stop_times.txt"))
        
        # Find Port Dickson stops
        pd_stops = stops[stops['stop_name'].str.contains('Port Dickson|PD', case=False, na=False)]
        t1_stops = stops[stops['stop_name'].str.contains('Terminal One', case=False, na=False)]
        print("PD stops:\n", pd_stops[['stop_id', 'stop_name']])
        print("T1 stops:\n", t1_stops[['stop_id', 'stop_name']])
        
        # Check trips that stop at PD and then T1
        pd_stop_ids = set(pd_stops['stop_id'])
        t1_stop_ids = set(t1_stops['stop_id'])
        
        pd_st = stop_times[stop_times['stop_id'].isin(pd_stop_ids)]
        t1_st = stop_times[stop_times['stop_id'].isin(t1_stop_ids)]
        
        merged = pd_st.merge(t1_st, on='trip_id', suffixes=('_pd', '_t1'))
        direct = merged[merged['stop_sequence_pd'] < merged['stop_sequence_t1']].copy()
        
        if len(direct) > 0:
            direct = direct.merge(trips[['trip_id', 'route_id']], on='trip_id')
            direct = direct.merge(routes[['route_id', 'route_short_name', 'route_long_name']], on='route_id')
            print(f"Direct trips found ({len(direct)}):")
            # Filter for departure >= 07:25:00
            valid = direct[direct['departure_time_pd'] >= '07:25:00'].sort_values('arrival_time_t1')
            print(valid[['departure_time_pd', 'arrival_time_t1', 'route_short_name', 'route_long_name']].head(10))
