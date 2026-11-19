import pandas as pd
from datetime import datetime, timedelta

stop_times = pd.read_csv("sources/SRC_d06cdc5bef2e__stop_times.txt", low_memory=False)
trips = pd.read_csv("sources/SRC_26d049dc8687__trips.txt", low_memory=False)

print("="*50 + "\nCASE: overnight-and-civil-time\n" + "="*50)

# Trip 1: 02-BEG--74-T2-3084
t1_id = "02-BEG--74-T2-3084"
t1_st = stop_times[stop_times['trip_id'] == t1_id].sort_values('stop_sequence')
print(f"Trip 1 stops: {len(t1_st)}")
print(t1_st[['stop_id', 'arrival_time', 'departure_time', 'stop_sequence']].iloc[[0, -1]])

# Destination row
dest_row = t1_st.iloc[-1]
dest_arr = dest_row['arrival_time']
print(f"Destination arrival: {dest_arr} at stop {dest_row['stop_id']}")

# Local time conversion:
# Service day Saturday 7 November 2026.
# 27:49:00 -> 27 hours - 24 hours = 03:49:00 on the following day (Sunday 8 November 2026).
# Local timezone is Australia/Melbourne.
# In November, Melbourne is in Daylight Saving Time (AEDT = UTC+11).
# 2026-11-08 03:49:00 AEDT (UTC+11) -> 2026-11-07 16:49:00 UTC!
import zoneinfo
tz = zoneinfo.ZoneInfo("Australia/Melbourne")
local_dt = datetime(2026, 11, 8, 3, 49, 0, tzinfo=tz)
utc_dt = local_dt.astimezone(zoneinfo.ZoneInfo("UTC"))
print(f"Local clock time: {local_dt.strftime('%Y-%m-%d %H:%M:%S %Z')}")
print(f"UTC date and time: {utc_dt.strftime('%Y-%m-%d %H:%M:%S %Z')}")

# Q3: Which service day should they check instead, and is this trip active on it?
# Service day is Saturday (7 November 2026).
t1_trip = trips[trips['trip_id'] == t1_id].iloc[0]
print(f"Trip service_id: {t1_trip['service_id']}")

# Trip 2: 02-BEG--74-T2-3076
t2_id = "02-BEG--74-T2-3076"
t2_st = stop_times[stop_times['trip_id'] == t2_id].sort_values('stop_sequence')
first_row = t2_st.iloc[0]
last_row = t2_st.iloc[-1]
print("\nTrip 2 stops:")
print(f"First stop: {first_row['stop_id']}, dep: {first_row['departure_time']}")
print(f"Last stop: {last_row['stop_id']}, arr: {last_row['arrival_time']}")

def to_sec(time_str):
    h, m, s = [int(x) for x in time_str.split(':')]
    return h * 3600 + m * 60 + s

dep_sec = to_sec(first_row['departure_time'])
arr_sec = to_sec(last_row['arrival_time'])
duration = arr_sec - dep_sec
print(f"Duration: {duration} seconds ({duration/60:.2f} minutes)")
arr_h = int(last_row['arrival_time'].split(':')[0])
print(f"Arrival hour: {arr_h} -> falls on following date: {arr_h >= 24}")
