import zipfile
import pandas as pd

with zipfile.ZipFile("sources/SRC_625739440a7f__seremban_a.zip") as z:
    calendar = pd.read_csv(z.open("calendar.txt"))
    print("Calendar:")
    print(calendar)
    
    trips = pd.read_csv(z.open("trips.txt"))
    stop_times = pd.read_csv(z.open("stop_times.txt"))
    stops = pd.read_csv(z.open("stops.txt"))

    # Join trips with routes N50 and N57
    n50_n57_trips = trips[trips['route_id'].isin(['N50', 'N57', 'N52'])]
    print("\nTrips count for N50, N57, N52:", len(n50_n57_trips))
    
    # Merge stop times
    st = stop_times.merge(n50_n57_trips, on='trip_id').merge(stops, on='stop_id')
    
    # Look at trips between 06:30 and 10:00
    st_morning = st[st['departure_time'].str[:2].isin(['06', '07', '08', '09'])]
    
    # Check stops for N50
    st_n50 = st[st['route_id'] == 'N50'].sort_values(['trip_id', 'stop_sequence'])
    print("\nN50 sample trip stops:")
    trip_sample = st_n50['trip_id'].iloc[0]
    print(st_n50[st_n50['trip_id'] == trip_sample][['stop_sequence', 'stop_name', 'arrival_time', 'departure_time']])
    
    # Check stops for N57
    st_n57 = st[st['route_id'] == 'N57'].sort_values(['trip_id', 'stop_sequence'])
    print("\nN57 sample trip stops:")
    trip_sample_57 = st_n57['trip_id'].iloc[0]
    print(st_n57[st_n57['trip_id'] == trip_sample_57][['stop_sequence', 'stop_name', 'arrival_time', 'departure_time']])
