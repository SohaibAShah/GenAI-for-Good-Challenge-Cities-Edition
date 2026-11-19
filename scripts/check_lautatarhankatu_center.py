import sqlite3
import json
import math

conn = sqlite3.connect("sources/SRC_022c9f4ad7d0__helsinki_graph.sqlite")
cursor = conn.cursor()

# 1. Parking object
cursor.execute("SELECT properties_json FROM nodes WHERE original_id = 'osm:relation/14189463';")
parking_props = json.loads(cursor.fetchone()[0])
print("Parking props:")
print(f"  center_x: {parking_props.get('center_x')}, center_y: {parking_props.get('center_y')}")
print(f"  location: {parking_props.get('location')}")
print(f"  other_tags: {parking_props.get('other_tags')}")
print(f"  matched: {parking_props.get('matched')}, reason: {parking_props.get('unmatched_reason')}")

# 2. Building BID_d3926519-85df-4b0f-9382-b717628195bb
cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes WHERE original_id = 'BID_d3926519-85df-4b0f-9382-b717628195bb';")
row = cursor.fetchone()
bld_props = json.loads(row[3])
print("\nBuilding BID_d3926519-85df-4b0f-9382-b717628195bb props:")
for k, v in sorted(bld_props.items()):
    print(f"  {k}: {v}")

# What other nodes have Lautatarhankatu 10?
cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes WHERE properties_json LIKE '%Lautatarhankatu 10%';")
rows = cursor.fetchall()
print(f"\nNodes with exact 'Lautatarhankatu 10': {len(rows)}")
for r in rows:
    p = json.loads(r[3])
    print(r[0], r[1], r[2], "center_x:", p.get("center_x"), "center_y:", p.get("center_y"), "bbox:", p.get("bbox"))

# Also check addr_street = Lautatarhankatu and addr_housenumber = 10
cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes WHERE properties_json LIKE '%\"addr_housenumber\": \"10\"%' AND properties_json LIKE '%Lautatarhankatu%';")
rows2 = cursor.fetchall()
print(f"\nOSM Nodes with Lautatarhankatu 10: {len(rows2)}")
for r in rows2:
    p = json.loads(r[3])
    print(r[0], r[1], r[2], "center_x:", p.get("center_x"), "center_y:", p.get("center_y"), "bbox:", p.get("bbox"))
