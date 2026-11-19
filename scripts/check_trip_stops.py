import zipfile
import pandas as pd

with zipfile.ZipFile("sources/SRC_625739440a7f__seremban_a.zip") as z:
    stop_times = pd.read_csv(z.open("stop_times.txt"))
    stops = pd.read_csv(z.open("stops.txt"))

st_trip = stop_times[stop_times["trip_id"] == "R1705007_T4"].merge(stops, on="stop_id").sort_values("stop_sequence")
print("First stop of R1705007_T4:")
print(st_trip[["stop_sequence", "stop_id", "stop_name", "arrival_time", "departure_time"]].iloc[0].to_dict())
print(st_trip[["stop_sequence", "stop_id", "stop_name", "arrival_time", "departure_time"]].tail(3))
