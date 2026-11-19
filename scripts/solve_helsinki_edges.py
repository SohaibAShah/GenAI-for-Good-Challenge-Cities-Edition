#!/usr/bin/env python3
import sqlite3
import pandas as pd
from pyproj import Transformer

conn = sqlite3.connect("sources/SRC_022c9f4ad7d0__helsinki_graph.sqlite")
df_e = pd.read_sql_query("SELECT * FROM edges LIMIT 2", conn)
print("Edges columns:", list(df_e.columns))

# Coordinate transform
# Projected coordinates use EPSG:3879 metres
transformer = Transformer.from_crs("EPSG:3879", "EPSG:4326", always_xy=True)
lon, lat = transformer.transform(25498468.916, 6675083.217)
print(f"WGS84 Lon: {lon:.6f}, Lat: {lat:.6f}")

bid_node = "4:6ca120f2-a7d5-4c5a-8241-00193ed45d64:208054"
edges_df = pd.read_sql_query(f"SELECT * FROM edges WHERE start_node_id = '{bid_node}' OR end_node_id = '{bid_node}'", conn)
print("Edges for building:\n", edges_df)

if len(edges_df) > 0:
    target = edges_df['end_node_id'].iloc[0]
    all_pointing = pd.read_sql_query(f"SELECT * FROM edges WHERE end_node_id = '{target}'", conn)
    print(f"Number of CityGML buildings pointing to OSM node {target}: {len(all_pointing)}")
    print(all_pointing[['start_node_id', 'end_node_id', 'type']])
