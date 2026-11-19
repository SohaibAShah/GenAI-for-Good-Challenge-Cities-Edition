import sqlite3
import json
import pandas as pd
import numpy as np

conn = sqlite3.connect("sources/SRC_022c9f4ad7d0__helsinki_graph.sqlite")
cursor = conn.cursor()

# Q1: Headline count for Building records, and original CityGML IDs
cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes;")
nodes = cursor.fetchall()

bld_nodes = []
bld_orig_ids = []
heights = []
missing_height_cnt = 0

for nid, orig_id, labels_str, props_str in nodes:
    labels = json.loads(labels_str)
    if "Building" in labels:
        bld_nodes.append((nid, orig_id, props_str))
        bld_orig_ids.append(orig_id)
        props = json.loads(props_str)
        # Check height property
        h = props.get("measured_height") or props.get("height") or props.get("bldg_measured_height")
        if h is not None:
            try:
                heights.append(float(h))
            except:
                missing_height_cnt += 1
        else:
            missing_height_cnt += 1

print(f"Total Building records: {len(bld_nodes):,}")
print(f"Unique original_ids: {len(set(bld_orig_ids)):,}")

# What is the normalisation rule for original CityGML IDs?
# Let's inspect some bld_orig_ids
print(f"Sample orig_ids: {bld_orig_ids[:10]}")

# Q4: Average recorded building height and missing count
print(f"\n--- Q4: Building Height ---")
print(f"Recorded heights count: {len(heights):,}")
print(f"Missing height count: {missing_height_cnt:,}")
if heights:
    print(f"Average height: {np.mean(heights):.2f} m")

# Q2: Building records with at least one OSM enrichment link
# Relationship types in edges
cursor.execute("SELECT DISTINCT relationship_type FROM edges;")
rel_types = [r[0] for r in cursor.fetchall()]
print(f"\nRelationship types in edges: {rel_types}")

cursor.execute("""
SELECT e.edge_id, e.start_node_id, e.end_node_id, e.relationship_type, n1.labels_json, n2.labels_json
FROM edges e
JOIN nodes n1 ON e.start_node_id = n1.node_id
JOIN nodes n2 ON e.end_node_id = n2.node_id
WHERE e.relationship_type LIKE '%OSM%' OR n2.labels_json LIKE '%Osm%' OR e.relationship_type LIKE '%MATCH%' OR e.relationship_type LIKE '%ENRICH%'
LIMIT 10;
""")
print(f"Sample OSM edges: {cursor.fetchall()}")

# Check all edges connected to Building nodes
bld_ids_set = set(n[0] for n in bld_nodes)
cursor.execute("SELECT edge_id, start_node_id, end_node_id, relationship_type FROM edges;")
all_edges = cursor.fetchall()

bld_with_osm = set()
osm_join_rows = []
for eid, s, e, rel in all_edges:
    if s in bld_ids_set and ("osm" in rel.lower() or "match" in rel.lower()):
        bld_with_osm.add(s)
        osm_join_rows.append((eid, s, e, rel))
    elif e in bld_ids_set and ("osm" in rel.lower() or "match" in rel.lower()):
        bld_with_osm.add(e)
        osm_join_rows.append((eid, s, e, rel))

print(f"Building nodes with OSM link: {len(bld_with_osm):,} out of {len(bld_nodes):,} ({(len(bld_with_osm)/len(bld_nodes))*100:.2f}%)")
print(f"Total matching edges found: {len(osm_join_rows):,}")
