#!/usr/bin/env python3
import re
from pathlib import Path

ifc_path = Path("/home/syed/PhD/Zindigi_Cities/sources/SRC_9d189c949620__1807_EP_AR_v18.ifc")

lines = {}
with open(ifc_path, "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        m = re.match(r"#(\d+)=", line)
        if m:
            lines[int(m.group(1))] = line.strip()

print("Room 3-1 space:", lines.get(10599))

# Placement chain
def trace_placement(pid):
    curr = pid
    total_z = 0.0
    while curr:
        line = lines.get(curr, '')
        print(f"Placement #{curr}: {line}")
        # IFCLOCALPLACEMENT(placement_rel_to, relative_placement)
        m = re.search(r"IFCLOCALPLACEMENT\(#?(\d+)?,#(\d+)\)", line)
        if m:
            rel_to = int(m.group(1)) if m.group(1) else None
            axis2 = int(m.group(2))
            # trace axis2
            axis_line = lines.get(axis2, '')
            print(f"  Axis2 #{axis2}: {axis_line}")
            # IFCAXIS2PLACEMENT3D(#location, #axis, #ref_dir)
            m_axis = re.search(r"IFCAXIS2PLACEMENT3D\(#(\d+)", axis_line)
            if m_axis:
                pt_id = int(m_axis.group(1))
                pt_line = lines.get(pt_id, '')
                print(f"    Point #{pt_id}: {pt_line}")
                # CARTESIANPOINT((x,y,z))
                m_pt = re.search(r"IFCCARTESIANPOINT\(\(([^)]+)\)\)", pt_line)
                if m_pt:
                    coords = [float(c.strip()) for c in m_pt.group(1).split(',')]
                    if len(coords) >= 3:
                        total_z += coords[2]
            curr = rel_to
        else:
            break
    return total_z

print("\n--- Tracing Placement #10513 ---")
base_z = trace_placement(10513)
print(f"Total Placement Z offset: {base_z} mm ({base_z / 1000.0} m)")

# Shape representation #10595
print("\n--- Tracing Shape #10595 ---")
shape_line = lines.get(10595, '')
print("ProductDefinitionShape:", shape_line)
m_reps = re.search(r"\(([^)]+)\)", shape_line)
if m_reps:
    rep_ids = [int(x.replace('#', '').strip()) for x in m_reps.group(1).split(',') if x.replace('#', '').strip().isdigit()]
    for rid in rep_ids:
        rline = lines.get(rid, '')
        print(f"ShapeRepresentation #{rid}: {rline}")
        # items in rep
        m_items = re.search(r"IFCSHAPEREPRESENTATION\([^,]+,[^,]+,[^,]+,\(([^)]+)\)\)", rline)
        if m_items:
            item_ids = [int(x.replace('#', '').strip()) for x in m_items.group(1).split(',') if x.replace('#', '').strip().isdigit()]
            for iid in item_ids:
                iline = lines.get(iid, '')
                print(f"  Item #{iid}: {iline}")
                if "IFCEXTRUDEDAREASOLID" in iline:
                    # check extrusion depth and position
                    m_ext = re.search(r"IFCEXTRUDEDAREASOLID\(#\d+,#(\d+),#\d+,([0-9.]+)\)", iline)
                    if m_ext:
                        solid_pos = int(m_ext.group(1))
                        depth = float(m_ext.group(2))
                        print(f"    Solid position #{solid_pos}: {lines.get(solid_pos)}")
                        print(f"    Extrusion depth: {depth} mm ({depth / 1000.0} m)")
