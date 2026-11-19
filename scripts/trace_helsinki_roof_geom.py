import sqlite3
import json

conn = sqlite3.connect("sources/SRC_022c9f4ad7d0__helsinki_graph.sqlite")
cursor = conn.cursor()

bldg_node = "4:6ca120f2-a7d5-4c5a-8241-00193ed45d64:696"

cursor.execute("SELECT start_node_id, end_node_id, relationship_type FROM edges WHERE start_node_id = ? AND relationship_type = 'HAS_BOUNDARY';", (bldg_node,))
boundaries = cursor.fetchall()
print(f"Total boundaries: {len(boundaries)}")

roof_nodes = []
for b in boundaries:
    cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes WHERE node_id = ?;", (b[1],))
    n = cursor.fetchone()
    props = json.loads(n[3])
    stype = props.get("surface_type")
    if stype == "RoofSurface":
        roof_nodes.append((n[0], n[1], props))
        print(f"\nRoofSurface: {n[0]} ({n[1]})")
        for k, v in sorted(props.items()):
            print(f"  {k}: {v}")

# Now let's trace geometry for these roof nodes!
for r_nid, r_orig, r_props in roof_nodes:
    print(f"\nTracing geometry for {r_nid}:")
    cursor.execute("SELECT start_node_id, end_node_id, relationship_type FROM edges WHERE start_node_id = ? OR end_node_id = ?;", (r_nid, r_nid))
    r_edges = cursor.fetchall()
    for re in r_edges:
        other = re[1] if re[0] == r_nid else re[0]
        cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes WHERE node_id = ?;", (other,))
        on = cursor.fetchone()
        print(f"  Edge: {re[0]} --> {re[1]} ({re[2]}) | Node: {on[0]} {on[1]} {on[2]}")
        # if geometry, trace deeper
        cursor.execute("SELECT start_node_id, end_node_id, relationship_type FROM edges WHERE start_node_id = ? OR end_node_id = ?;", (on[0], on[0]))
        sub_edges = cursor.fetchall()
        for se in sub_edges:
            sub_other = se[1] if se[0] == on[0] else se[0]
            if sub_other != r_nid and sub_other != bldg_node:
                cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes WHERE node_id = ?;", (sub_other,))
                son = cursor.fetchone()
                print(f"    Sub-edge: {se[0]} --> {se[1]} ({se[2]}) | Node: {son[0]} {son[1]} {son[2]}")
                # check props
                sp = json.loads(son[3])
                for sk in ["coordinates", "pos_list", "points", "wkt", "geometry", "ring"]:
                    if sk in sp:
                        print(f"      {sk}: {sp[sk]}")
