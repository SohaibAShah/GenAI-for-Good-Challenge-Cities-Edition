#!/usr/bin/env python3
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
trips_file = PROJECT_ROOT / "sources/SRC_26d049dc8687__trips.txt"
stop_times_file = PROJECT_ROOT / "sources/SRC_d06cdc5bef2e__stop_times.txt"
transfers_file = PROJECT_ROOT / "sources/SRC_98d8b66003b6__transfers.txt"
routes_file = PROJECT_ROOT / "sources/SRC_e461db035eba__routes.txt"
guide_file = PROJECT_ROOT / "sources/SRC_acc30d17ad8d__ReadingGuide.txt"

if guide_file.exists():
    with open(guide_file, "r") as f:
        print("=== ReadingGuide.txt ===")
        print(f.read())

print("Loading trips.txt...")
df_trips = pd.read_csv(trips_file, dtype=str)
print("Trips columns:", list(df_trips.columns))

# Q1: Replacement trip: 02-WER-R-73-T5_WD07-BW0001
rep_trip_id = "02-WER-R-73-T5_WD07-BW0001"
trip_row = df_trips[df_trips['trip_id'] == rep_trip_id]
print(f"\nReplacement trip {rep_trip_id}:")
print(trip_row.to_dict(orient='records'))

# Q2: Through pair: 02-ALM--73-T5-2212 → 02-BEG--73-T5-3613 at Flinders Street
pair_in = "02-ALM--73-T5-2212"
pair_out = "02-BEG--73-T5-3613"
print(f"\nThrough pair in trips: in={pair_in in df_trips['trip_id'].values}, out={pair_out in df_trips['trip_id'].values}")

# Check block_id for through trip
row_in = df_trips[df_trips['trip_id'] == pair_in]
row_out = df_trips[df_trips['trip_id'] == pair_out]
print("Trip IN:", row_in[['trip_id', 'block_id', 'route_id']].to_dict(orient='records'))
print("Trip OUT:", row_out[['trip_id', 'block_id', 'route_id']].to_dict(orient='records'))

# Check stop_times at Flinders Street
print("\nLoading stop_times for through pair...")
df_st = pd.read_csv(stop_times_file, dtype=str)
st_in = df_st[df_st['trip_id'] == pair_in]
st_out = df_st[df_st['trip_id'] == pair_out]
print("Last stop of IN trip:")
print(st_in.iloc[-1].to_dict())
print("First stop of OUT trip:")
print(st_out.iloc[0].to_dict())

# Check transfers between pair_in and pair_out or Flinders Street
print("\nLoading transfers.txt...")
df_tr = pd.read_csv(transfers_file, dtype=str)
print("Transfers columns:", list(df_tr.columns))
print(f"Total transfers: {len(df_tr)}")
# Check transfers involving pair_in or pair_out
tr_pair = df_tr[(df_tr.get('from_trip_id', '') == pair_in) | (df_tr.get('to_trip_id', '') == pair_out)]
print("Transfers for pair:\n", tr_pair)

# Q3: empty min_transfer_time
empty_min = df_tr[df_tr['min_transfer_time'].isna() | (df_tr['min_transfer_time'] == '')]
print(f"Transfers with empty min_transfer_time: {len(empty_min)} / {len(df_tr)}")
print(empty_min.head(5))

# Q4: replacement buses and route_type
print("\nLoading routes.txt...")
df_routes = pd.read_csv(routes_file, dtype=str)
print("Routes columns:", list(df_routes.columns))
print("Route types:", df_routes['route_type'].value_counts())
# Find replacement buses
rep_routes = df_routes[df_routes['route_short_name'].str.contains('Replacement|Repl', case=False, na=False) |
                       df_routes['route_long_name'].str.contains('Replacement|Repl', case=False, na=False) |
                       df_routes['route_id'].str.contains('-R-', case=False, na=False)]
print(f"Total replacement bus routes found: {len(rep_routes)}")
print("Route types of replacement bus routes:")
print(rep_routes['route_type'].value_counts())
slipping_through = rep_routes[rep_routes['route_type'] != '400']
print(f"Replacement routes NOT having route_type=400: {len(slipping_through)}")
print(slipping_through[['route_id', 'route_short_name', 'route_long_name', 'route_type']])
