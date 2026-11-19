import sqlite3
import json
import numpy as np

conn = sqlite3.connect("sources/SRC_022c9f4ad7d0__helsinki_graph.sqlite")
cursor = conn.cursor()

bldg_id = "BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf"
cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes WHERE original_id = ? OR node_id LIKE ?;", (bldg_id, f"%{bldg_id}%"))
rows = cursor.fetchall()
print(f"Building nodes: {len(rows)}")
for r in rows:
    print(r[0], r[1], r[2])
    props = json.loads(r[3])
    for k, v in sorted(props.items()):
        if k not in ["address_xml", "external_reference_xml"]:
            print(f"  {k}: {v}")

# Let's find all edges connected to this building node
nid = rows[0][0]
cursor.execute("SELECT start_node_id, end_node_id, relationship_type, properties_json FROM edges WHERE start_node_id = ? OR end_node_id = ?;", (nid, nid))
edges = cursor.fetchall()
print(f"\nEdges connected to building: {len(edges)}")
for e in edges:
    print(e[0], "-->", e[1], f"({e[2]})")
    other = e[1] if e[0] == nid else e[0]
    cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes WHERE node_id = ?;", (other,))
    onode = cursor.fetchone()
    print("   Node:", onode[0], onode[1], onode[2])
    oprops = json.loads(onode[3])
    for k, v in sorted(oprops.items()):
        print(f"     {k}: {v}")
