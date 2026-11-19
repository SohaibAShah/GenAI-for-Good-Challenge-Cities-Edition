import sqlite3
import json
import math

conn = sqlite3.connect("sources/SRC_022c9f4ad7d0__helsinki_graph.sqlite")
cursor = conn.cursor()

# Find parking relation 14189463
cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes WHERE original_id LIKE '%14189463%' OR node_id LIKE '%14189463%';")
rows = cursor.fetchall()
print(f"Parking relation rows: {len(rows)}")
parking_node = None
for r in rows:
    print("Parking node:")
    print("  node_id:", r[0])
    print("  original_id:", r[1])
    print("  labels:", r[2])
    props = json.loads(r[3])
    parking_node = props
    for k, v in sorted(props.items()):
        print(f"    {k}: {v}")

# Find Lautatarhankatu 10 office
# Let's search for Lautatarhankatu in nodes
cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes WHERE properties_json LIKE '%Lautatarhankatu%' OR properties_json LIKE '%lautatarhankatu%';")
office_rows = cursor.fetchall()
print(f"\nOffice matches: {len(office_rows)}")
office_node = None
for r in office_rows:
    props = json.loads(r[3])
    print("Match:", r[0], r[1], r[2])
    for k, v in sorted(props.items()):
        if "lautatarhan" in str(v).lower() or "10" in str(v):
            print(f"    {k}: {v}")
    if props.get("housenumber") == "10" or props.get("addr:housenumber") == "10" or "10" in str(props.get("name")):
        office_node = props

# If no direct office_node from that query, search building or street
if not office_node:
    for r in office_rows:
        props = json.loads(r[3])
        print("Detailed props for match:")
        print(json.dumps(props, indent=2))
