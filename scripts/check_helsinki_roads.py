import sqlite3
import json

conn = sqlite3.connect("sources/SRC_022c9f4ad7d0__helsinki_graph.sqlite")
cursor = conn.cursor()

# 1. Total records with exact OsmRoad label
cursor.execute("SELECT node_id, original_id, properties_json FROM nodes WHERE labels_json LIKE '%\"OsmRoad\"%';")
road_rows = cursor.fetchall()
print(f"Total OsmRoad records: {len(road_rows)}")

nodes_cnt = 0
ways_cnt = 0
rels_cnt = 0
street_lamp_cnt = 0

names_to_records = {}

for nid, orig_id, props_str in road_rows:
    props = json.loads(props_str)
    otype = props.get("osm_type")
    if otype == "node":
        nodes_cnt += 1
        # Check street_lamp
        # check osm_highway or other_tags or osm_man_made
        if props.get("osm_highway") == "street_lamp" or props.get("osm_man_made") == "street_lamp" or "street_lamp" in props_str:
            street_lamp_cnt += 1
    elif otype == "way":
        ways_cnt += 1
    elif otype == "relation":
        rels_cnt += 1
    else:
        print(f"Unknown osm_type: {otype} for {orig_id}")
    
    # Check street names for counterexample
    name = props.get("osm_name") or props.get("name")
    if name:
        names_to_records.setdefault(name, []).append((nid, orig_id, props.get("osm_highway")))

print(f"Breakdown: Nodes={nodes_cnt}, Ways={ways_cnt}, Relations={rels_cnt}")
print(f"Total = {nodes_cnt + ways_cnt + rels_cnt}")
print(f"Street lamp tagged node count: {street_lamp_cnt}")

# Let's inspect the street lamp node properties specifically
cursor.execute("SELECT properties_json FROM nodes WHERE labels_json LIKE '%\"OsmRoad\"%' AND properties_json LIKE '%street_lamp%';")
lamp_rows = cursor.fetchall()
print(f"\nExact properties matching 'street_lamp': {len(lamp_rows)}")
for lr in lamp_rows[:5]:
    print("  ", lr[0])

# Top duplicated road names (proving one road consists of multiple OSM records/ways)
print("\nTop roads with multiple records:")
for name, recs in sorted(names_to_records.items(), key=lambda x: len(x[1]), reverse=True)[:10]:
    print(f"  {name}: {len(recs)} records (e.g. {recs[0][1]}, {recs[1][1]})")
