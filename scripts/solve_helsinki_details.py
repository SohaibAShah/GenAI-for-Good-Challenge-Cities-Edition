import sqlite3
import json

conn = sqlite3.connect("sources/SRC_022c9f4ad7d0__helsinki_graph.sqlite")
cursor = conn.cursor()

# Query ENRICHED_BY edges
cursor.execute("""
SELECT edge_id, start_node_id, end_node_id, relationship_type
FROM edges
WHERE relationship_type = 'ENRICHED_BY';
""")
enrich_edges = cursor.fetchall()
print(f"Total ENRICHED_BY edges: {len(enrich_edges):,}")

start_nodes = set(r[1] for r in enrich_edges)
end_nodes = set(r[2] for r in enrich_edges)
print(f"Distinct start_node_ids: {len(start_nodes):,}")
print(f"Distinct end_node_ids: {len(end_nodes):,}")

# Check what labels start_nodes and end_nodes have
cursor.execute(f"SELECT labels_json FROM nodes WHERE node_id IN ({','.join(['?']*len(start_nodes))});", list(start_nodes))
start_labels = set(r[0] for r in cursor.fetchall())
print(f"Start node labels: {start_labels}")

cursor.execute(f"SELECT labels_json FROM nodes WHERE node_id IN ({','.join(['?']*len(end_nodes))});", list(end_nodes))
end_labels = set(r[0] for r in cursor.fetchall())
print(f"End node labels: {end_labels}")

# Building records with at least one OSM enrichment link
# Total buildings was 2,980. How many in start_nodes are Building?
cursor.execute(f"SELECT COUNT(*) FROM nodes WHERE node_id IN ({','.join(['?']*len(start_nodes))}) AND labels_json LIKE '%Building%';", list(start_nodes))
bld_enrich_cnt = cursor.fetchone()[0]
cursor.execute("SELECT COUNT(*) FROM nodes WHERE labels_json LIKE '%\"Building\"%';")
total_bld = cursor.fetchone()[0]
pct_bld_enrich = (bld_enrich_cnt / total_bld) * 100.0
print(f"Building records with OSM enrichment: {bld_enrich_cnt:,} / {total_bld:,} ({pct_bld_enrich:.2f}%)")

# Check Dataset node's bounding box vs actual records
cursor.execute("SELECT node_id, labels_json, properties_json FROM nodes WHERE labels_json LIKE '%Dataset%';")
dataset_nodes = cursor.fetchall()
for dn in dataset_nodes:
    print(f"\nDataset node: {dn[1]}")
    print(f"Properties: {dn[2]}")

# Check normalisation rule in SourceProjection.json
with open("sources/SRC_cf3491f58108__SourceProjection.json", "r", encoding="utf-8") as f:
    proj_meta = json.load(f)
    print("\n--- SourceProjection.json ---")
    print(json.dumps(proj_meta, indent=2)[:1000])
