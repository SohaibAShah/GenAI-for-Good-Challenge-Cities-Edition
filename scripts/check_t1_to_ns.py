import zipfile
import pandas as pd

with zipfile.ZipFile("sources/SRC_625739440a7f__seremban_a.zip") as z:
    trips = pd.read_csv(z.open("trips.txt"))
    stop_times = pd.read_csv(z.open("stop_times.txt"))
    stops = pd.read_csv(z.open("stops.txt"))

st = stop_times.merge(trips, on="trip_id").merge(stops, on="stop_id")

# Check all routes serving Terminal 1 and Nilai Sentral
t1_trips = set(st[st["stop_name"] == "TERMINAL1"]["trip_id"])
ns_trips = set(st[st["stop_name"] == "NILAI SENTRAL"]["trip_id"])
common_trips = t1_trips.intersection(ns_trips)

st_common = st[st["trip_id"].isin(common_trips)]
# Get dep from T1 and arr at NS
t1_stops = st_common[st_common["stop_name"] == "TERMINAL1"][["trip_id", "route_id", "stop_sequence", "departure_time"]].rename(columns={"departure_time": "dep_t1", "stop_sequence": "seq_t1"})
ns_stops = st_common[st_common["stop_name"] == "NILAI SENTRAL"][["trip_id", "stop_sequence", "arrival_time"]].rename(columns={"arrival_time": "arr_ns", "stop_sequence": "seq_ns"})

t1_to_ns = t1_stops.merge(ns_stops, on="trip_id")
# Only forward trips where seq_t1 < seq_ns
t1_to_ns = t1_to_ns[t1_to_ns["seq_t1"] < t1_to_ns["seq_ns"]].sort_values("dep_t1")

print("=== ALL TRIPS FROM TERMINAL 1 TO NILAI SENTRAL ===")
print(t1_to_ns[(t1_to_ns["dep_t1"] >= "06:30") & (t1_to_ns["dep_t1"] <= "08:30")])
