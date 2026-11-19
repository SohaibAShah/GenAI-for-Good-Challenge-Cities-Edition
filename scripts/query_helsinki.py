import sqlite3
import json
import pandas as pd

conn = sqlite3.connect("sources/SRC_022c9f4ad7d0__helsinki_graph.sqlite")
cursor = conn.cursor()

# 1. Headline count for Building records and original CityGML IDs
cursor.execute("SELECT node_id, original_id, labels_json, properties_json FROM nodes;")
nodes = cursor.fetchall()

building_nodes = []
for n in nodes:
    labels = json.loads(n[2])
    if "Building" in labels:
        building_nodes.append(n)

print(f"Total Building nodes: {len(building_nodes):,}")
# Check original_ids
orig_ids = [n[1] for n in building_nodes]
unique_orig_ids = set(orig_ids)
print(f"Unique original_ids: {len(unique_orig_ids):,}")

# What is the stated normalisation rule? Check SourceGuide.md
with open("sources/SRC_5f1870bb7bc7__SourceGuide.md", "r", encoding="utf-8") as f:
    print("\n--- SourceGuide.md ---")
    print(f.read())
