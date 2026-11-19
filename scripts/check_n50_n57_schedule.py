import zipfile
import pandas as pd

with zipfile.ZipFile("sources/SRC_625739440a7f__seremban_a.zip") as z:
    trips = pd.read_csv(z.open("trips.txt"))
    stop_times = pd.read_csv(z.open("stop_times.txt"))
    stops = pd.read_csv(z.open("stops.txt"))

st = stop_times.merge(trips, on="trip_id").merge(stops, on="stop_id")

# N50
n50 = st[st["route_id"] == "N50"]
t1_dep = n50[n50["stop_sequence"] == 1][["trip_id", "departure_time"]].rename(columns={"departure_time": "dep_t1"})
ns_arr = n50[n50["stop_name"] == "NILAI SENTRAL"][["trip_id", "arrival_time"]].rename(columns={"arrival_time": "arr_ns"})
n50_sched = t1_dep.merge(ns_arr, on="trip_id").sort_values("dep_t1")

print("=== N50 TRIPS (Terminal 1 -> Nilai Sentral) ===")
print(n50_sched[(n50_sched["dep_t1"] >= "06:30") & (n50_sched["dep_t1"] <= "09:00")])

# N57
n57 = st[st["route_id"] == "N57"]
ns_dep = n57[n57["stop_sequence"] == 1][["trip_id", "departure_time"]].rename(columns={"departure_time": "dep_ns"})
klia_arr = n57[n57["stop_name"] == "KLIA2"][["trip_id", "arrival_time"]].rename(columns={"arrival_time": "arr_klia2"})
n57_sched = ns_dep.merge(klia_arr, on="trip_id").sort_values("dep_ns")

print("\n=== N57 TRIPS (Nilai Sentral -> KLIA2) ===")
print(n57_sched[(n57_sched["dep_ns"] >= "07:00") & (n57_sched["dep_ns"] <= "09:30")])
