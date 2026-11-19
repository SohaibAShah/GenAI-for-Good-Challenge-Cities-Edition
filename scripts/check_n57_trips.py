import zipfile
import pandas as pd

with zipfile.ZipFile("sources/SRC_625739440a7f__seremban_a.zip") as z:
    trips = pd.read_csv(z.open("trips.txt"))
    stop_times = pd.read_csv(z.open("stop_times.txt"))
    stops = pd.read_csv(z.open("stops.txt"))

st = stop_times.merge(trips, on="trip_id").merge(stops, on="stop_id")

# Find all N57 trips from Nilai Sentral to KLIA2
n57 = st[st["route_id"] == "N57"]
ns = n57[n57["stop_name"] == "NILAI SENTRAL"][["trip_id", "departure_time", "stop_sequence"]].rename(columns={"departure_time": "dep_ns", "stop_sequence": "seq_ns"})
klia = n57[n57["stop_name"] == "KLIA2"][["trip_id", "arrival_time", "stop_sequence"]].rename(columns={"arrival_time": "arr_klia", "stop_sequence": "seq_klia"})

n57_m = ns.merge(klia, on="trip_id")
n57_forward = n57_m[n57_m["seq_ns"] < n57_m["seq_klia"]].sort_values("dep_ns")
print("=== N57 TRIPS FROM NILAI SENTRAL TO KLIA2 ===")
print(n57_forward)
