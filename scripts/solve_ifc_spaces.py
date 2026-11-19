#!/usr/bin/env python3
import re
from pathlib import Path

ifc_path = Path("/home/syed/PhD/Zindigi_Cities/sources/SRC_9d189c949620__1807_EP_AR_v18.ifc")

storeys = {
    162: 'Vundament',
    7340: '1.korrus',
    109228: '2.korrus',
    172511: '3.korrus',
    225872: '4.korrus',
    279276: '5.korrus',
    339235: 'Katus'
}

# Find all IfcRelAggregates
rel_aggregates = []
spaces = {}
with open(ifc_path, "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if "IFCRELAGGREGATES" in line:
            rel_aggregates.append(line.strip())
        if "IFCSPACE(" in line:
            # e.g. #12345= IFCSPACE('guid',#12,'name',...
            m = re.match(r"#(\d+)=\s*IFCSPACE\(([^;]+)\);", line.strip())
            if m:
                spaces[int(m.group(1))] = line.strip()

print(f"Total spaces: {len(spaces)}")

# Check which storeys aggregate IfcSpace
storey_spaces = {s: [] for s in storeys.values()}
for rel in rel_aggregates:
    # e.g. #...= IFCRELAGGREGATES('guid',#12,$,$,#relating_object,(#related_objects));
    m = re.search(r"IFCRELAGGREGATES\([^,]+,[^,]+,[^,]+,[^,]+,#(\d+),\(([^)]+)\)\)", rel)
    if m:
        parent_id = int(m.group(1))
        children_ids = [int(x.strip().replace('#', '')) for x in m.group(2).split(',') if x.strip().replace('#', '').isdigit()]
        if parent_id in storeys:
            s_name = storeys[parent_id]
            sp_children = [cid for cid in children_ids if cid in spaces]
            storey_spaces[s_name].extend(sp_children)

print("\nSpaces per storey:")
for s_name, sp_list in storey_spaces.items():
    print(f"  {s_name}: {len(sp_list)} spaces")

# Find room 3-1
print("\nSearching room 3-1...")
for sid, text in spaces.items():
    if "'3-1'" in text:
        print(f"Room 3-1: #{sid} -> {text}")
        target_sid = sid
        break

# Let's inspect representation of room 3-1
# Let's write a function to trace room 3-1 geometry
