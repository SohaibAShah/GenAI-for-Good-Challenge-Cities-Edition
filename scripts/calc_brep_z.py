#!/usr/bin/env python3
import re

ifc_path = "sources/SRC_9d189c949620__1807_EP_AR_v18.ifc"

lines = {}
with open(ifc_path, "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        m = re.match(r"#(\d+)=", line)
        if m:
            lines[int(m.group(1))] = line.strip()

# 10572 is IfcClosedShell
shell_line = lines.get(10572, "")
print("Shell line:", shell_line[:100])

# Collect all faces
face_ids = [int(x.replace('#', '').strip()) for x in re.findall(r"#\d+", shell_line)]
print(f"Total faces in shell: {len(face_ids)}")

point_ids = set()
for fid in face_ids:
    fline = lines.get(fid, "")
    # face has bounds: IFCFACEOUTERBOUND(#polyloop, .T.)
    b_ids = [int(x.replace('#', '').strip()) for x in re.findall(r"#\d+", fline)]
    for bid in b_ids:
        bline = lines.get(bid, "")
        if "IFCPOLYLOOP" in bline:
            pt_ids = [int(x.replace('#', '').strip()) for x in re.findall(r"#\d+", bline)]
            point_ids.update(pt_ids)

print(f"Total distinct points in Brep: {len(point_ids)}")

z_coords = []
all_pts = []
for pid in point_ids:
    pline = lines.get(pid, "")
    m = re.search(r"IFCCARTESIANPOINT\(\(([^)]+)\)\)", pline)
    if m:
        coords = [float(c.strip()) for c in m.group(1).split(',')]
        if len(coords) == 3:
            z_coords.append(coords[2])
            all_pts.append(coords)

min_z_mm = min(z_coords)
max_z_mm = max(z_coords)
span_mm = max_z_mm - min_z_mm

print(f"Brep local Z min: {min_z_mm} mm ({min_z_mm / 1000.0} m)")
print(f"Brep local Z max: {max_z_mm} mm ({max_z_mm / 1000.0} m)")
print(f"Brep local Z span: {span_mm} mm ({span_mm / 1000.0} m)")

# Now check placement chain to model-world
# Note: #10513 has relative placement point #10510 with z=0
# #7339 has z=0
# #126 has z=0
# #86 has z=0
# Let's check #86:
print("#86:", lines.get(86))
print("#85:", lines.get(85))

# So local Z == model-world Z!
print(f"\nModel-world Z:")
print(f"Minimum Z: {min_z_mm / 1000.0:.2f} m")
print(f"Maximum Z: {max_z_mm / 1000.0:.2f} m")
print(f"Vertical span: {span_mm / 1000.0:.2f} m")
