import sqlite3
import json

conn = sqlite3.connect("sources/SRC_022c9f4ad7d0__helsinki_graph.sqlite")
cursor = conn.cursor()

# 1. Total records with exact OsmVegetation label
cursor.execute("SELECT COUNT(*) FROM nodes WHERE labels_json LIKE '%\"OsmVegetation\"%';")
veg_count = cursor.fetchone()[0]
print(f"Total OsmVegetation records: {veg_count}")

# 2. Inspect relations 64489 and 76186
for rel_id in ["64489", "76186", "relation/64489", "relation/76186"]:
    cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes WHERE original_id LIKE ? OR node_id LIKE ?;", (f"%{rel_id}%", f"%{rel_id}%"))
    rows = cursor.fetchall()
    print(f"\nQuery for {rel_id}: {len(rows)} rows found")
    for r in rows:
        print("  node_id:", r[0])
        print("  original_id:", r[1])
        print("  labels:", r[2])
        props = json.loads(r[3])
        print("  properties:")
        for k, v in sorted(props.items()):
            print(f"    {k}: {v}")

# Also check geometry or polygon nodes attached to these relations
for rel_num in [64489, 76186]:
    cursor.execute("SELECT node_id FROM nodes WHERE original_id LIKE ? OR node_id LIKE ?;", (f"%{rel_num}%", f"%{rel_num}%"))
    rn = cursor.fetchall()
    for r in rn:
        nid = r[0]
        cursor.execute("SELECT start_node_id, end_node_id, relationship_type FROM edges WHERE start_node_id = ? OR end_node_id = ?;", (nid, nid))
        edges = cursor.fetchall()
        print(f"\nEdges for {nid} ({len(edges)}):")
        for e in edges[:10]:
            print("   ", e)
