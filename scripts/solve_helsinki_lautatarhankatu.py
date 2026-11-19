#!/usr/bin/env python3
import sqlite3
import json
import pandas as pd
from pathlib import Path
from pyproj import Transformer

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
db_path = PROJECT_ROOT / "sources/SRC_022c9f4ad7d0__helsinki_graph.sqlite"

conn = sqlite3.connect(db_path)
bid = "BID_d3926519-85df-4b0f-9382-b717628195bb"

cursor = conn.cursor()
cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes WHERE node_id = ? OR original_id = ? OR node_id LIKE '%d3926519%' OR original_id LIKE '%d3926519%'", (bid, bid))
rows = cursor.fetchall()
print(f"Matching rows for building: {len(rows)}")
for r in rows:
    print("node_id:", r[0])
    print("original_id:", r[1])
    print("labels:", r[2])
    props = json.loads(r[3])
    print("properties:")
    for k, v in sorted(props.items()):
        print(f"  {k}: {v}")

    # find edges
    cursor.execute("SELECT start_node, end_node, type, properties_json FROM edges WHERE start_node = ? OR end_node = ?", (r[0], r[0]))
    edges = cursor.fetchall()
    print("Edges:", len(edges))
    for e in edges:
        print("  edge:", e[0], "-->", e[1], "| type:", e[2])
        other_node = e[1] if e[0] == r[0] else e[0]
        cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes WHERE node_id = ?", (other_node,))
        osm_row = cursor.fetchone()
        if osm_row:
            print("  linked node:", osm_row[0], osm_row[1], osm_row[2])
            osm_props = json.loads(osm_row[3])
            print("  osm properties:")
            for ok, ov in sorted(osm_props.items()):
                print(f"    {ok}: {ov}")
        
        # Check if other buildings also link to this other_node
        cursor.execute("SELECT start_node, end_node FROM edges WHERE (start_node = ? OR end_node = ?) AND (start_node != ? AND end_node != ?)", (other_node, other_node, r[0], r[0]))
        other_edges = cursor.fetchall()
        print(f"  Other edges linking to {other_node}: {len(other_edges)}")
        for oe in other_edges:
            print("    shared edge:", oe[0], "-->", oe[1])
