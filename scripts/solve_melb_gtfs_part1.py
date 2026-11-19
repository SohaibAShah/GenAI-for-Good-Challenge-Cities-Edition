import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import networkx as nx
from pyproj import Geod
geod = Geod(ellps="WGS84")

def calc_wgs84_dist(lat1, lon1, lat2, lon2):
    _, _, dist = geod.inv(lon1, lat1, lon2, lat2)
    return dist

print("Loading Melbourne GTFS files...")
agency = pd.read_csv("sources/SRC_179f38e05b94__agency.txt")
stops = pd.read_csv("sources/SRC_9d999a4195e2__stops.txt", low_memory=False)
routes = pd.read_csv("sources/SRC_e461db035eba__routes.txt")
trips = pd.read_csv("sources/SRC_26d049dc8687__trips.txt", low_memory=False)
stop_times = pd.read_csv("sources/SRC_d06cdc5bef2e__stop_times.txt", low_memory=False)
calendar = pd.read_csv("sources/SRC_dd4d119167a0__calendar.txt")
calendar_dates = pd.read_csv("sources/SRC_a499bf6a5ce6__calendar_dates.txt")
pathways = pd.read_csv("sources/SRC_4777e72e4288__pathways.txt")
levels = pd.read_csv("sources/SRC_5c706a161653__levels.txt")
transfers = pd.read_csv("sources/SRC_98d8b66003b6__transfers.txt")
shapes = pd.read_csv("sources/SRC_d7a61e0acc5f__shapes.txt", low_memory=False)

print("Files loaded successfully.")

# =========================================================================
# Case 1: snapshot-and-record-identity (4 Qs)
# =========================================================================
print("\n" + "="*50 + "\nCASE: snapshot-and-record-identity\n" + "="*50)

# Q1: break down stops.txt into stop/platform-coded rows, stations, entrances and generic nodes
# location_type: 0/blank = stop/platform, 1 = station, 2 = entrance, 3 = generic node
lt = stops['location_type'].fillna(0).astype(int)
print("Q1: stops breakdown by location_type:\n", lt.value_counts())
n_plat = (lt == 0).sum()
n_station = (lt == 1).sum()
n_ent = (lt == 2).sum()
n_node = (lt == 3).sum()
n_boarding = (lt == 4).sum() if 4 in lt.values else 0
print(f"Total rows: {len(stops)}, Platforms/stops (0): {n_plat}, Stations (1): {n_station}, Entrances (2): {n_ent}, Generic nodes (3): {n_node}")

# Q2: Who publishes this feed, and which time zone should we use?
print("Q2: Agency info:\n", agency[['agency_name', 'agency_timezone']])

# Q3: shapes.txt coordinate records and distinct shape IDs
n_shape_pts = len(shapes)
n_distinct_shapes = shapes['shape_id'].nunique()
print(f"Q3: shapes.txt points: {n_shape_pts}, distinct shape IDs: {n_distinct_shapes}")

# Q4: Trip table total trip IDs, and how many active on 4 November 2026?
# 4 November 2026 is Wednesday (2026-11-04)
# In calendar.txt: start_date <= 20261104 <= end_date and wednesday == 1
# Plus exceptions in calendar_dates: exception_type 1 = added, 2 = removed
dt_str = "20261104"
day_of_week = "wednesday"
cal_active = calendar[(calendar['start_date'] <= int(dt_str)) & (calendar['end_date'] >= int(dt_str)) & (calendar[day_of_week] == 1)]['service_id'].tolist()
exceptions = calendar_dates[calendar_dates['date'] == int(dt_str)]
added = exceptions[exceptions['exception_type'] == 1]['service_id'].tolist()
removed = exceptions[exceptions['exception_type'] == 2]['service_id'].tolist()
active_services_nov4 = set(cal_active).union(set(added)) - set(removed)
active_trips_nov4 = trips[trips['service_id'].isin(active_services_nov4)]
print(f"Q4: Total trip IDs: {len(trips)}, Active on 2026-11-04 (Wed): {len(active_trips_nov4)}")
