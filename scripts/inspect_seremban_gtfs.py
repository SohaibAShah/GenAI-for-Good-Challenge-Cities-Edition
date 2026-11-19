import zipfile
import pandas as pd
import io

print("=== INSPECTING SEREMBAN GTFS ===")
for name in ["sources/SRC_625739440a7f__seremban_a.zip", "sources/SRC_e4d02c4824ef__seremban_b.zip"]:
    print(f"\n--- {name} ---")
    with zipfile.ZipFile(name) as z:
        routes = pd.read_csv(z.open("routes.txt"))
        print("Routes:")
        print(routes[['route_id', 'route_short_name', 'route_long_name']])
        
        stops = pd.read_csv(z.open("stops.txt"))
        print("\nMatching stops:")
        print(stops[stops['stop_name'].str.contains("TERMINAL|NILAI|KLIA", case=False, na=False)][['stop_id', 'stop_name']])
