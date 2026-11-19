import numpy as np

# Coordinates of Ring 1
r1_pts = np.array([
    [25499099.7388, 6675516.0338, 13.1775],
    [25499111.3819, 6675518.9385, 13.1775],
    [25499110.2322, 6675523.5472, 9.1983],
    [25499098.5890, 6675520.6425, 9.1983],
])

# Coordinates of Ring 2
r2_pts = np.array([
    [25499100.8886, 6675511.4250, 9.1983],
    [25499112.5317, 6675514.3297, 9.1983],
    [25499111.3819, 6675518.9385, 13.1775],
    [25499099.7388, 6675516.0338, 13.1775],
])

def polygon_3d_area_and_normal(pts):
    # Newell's method for 3D polygon normal and area
    normal = np.zeros(3)
    n = len(pts)
    for i in range(n):
        p1 = pts[i]
        p2 = pts[(i + 1) % n]
        normal[0] += (p1[1] - p2[1]) * (p1[2] + p2[2])
        normal[1] += (p1[2] - p2[2]) * (p1[0] + p2[0])
        normal[2] += (p1[0] - p2[0]) * (p1[1] + p2[1])
    norm_len = np.linalg.norm(normal)
    unit_normal = normal / norm_len
    area_3d = 0.5 * norm_len
    return area_3d, unit_normal

def polygon_2d_area(pts):
    # Standard 2D shoelace formula on XY
    x = pts[:, 0]
    y = pts[:, 1]
    return 0.5 * np.abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1)))

area1_3d, norm1 = polygon_3d_area_and_normal(r1_pts)
area1_2d = polygon_2d_area(r1_pts)

area2_3d, norm2 = polygon_3d_area_and_normal(r2_pts)
area2_2d = polygon_2d_area(r2_pts)

# Tilt angle above horizontal:
# Normal vector dot [0, 0, 1] gives cos(theta) where theta is angle with vertical (z).
# Tilt above horizontal is 90 - angle_with_vertical, or angle from horizontal plane.
# If normal has angle phi with z-axis (cos(phi) = |nz|), then the plane's tilt above horizontal is phi.
# That is: cos(tilt) = |nz| / ||n|| = area_2d / area_3d.
tilt1_deg = np.degrees(np.arccos(np.clip(abs(norm1[2]), 0, 1)))
tilt2_deg = np.degrees(np.arccos(np.clip(abs(norm2[2]), 0, 1)))

total_3d = area1_3d + area2_3d
total_2d = area1_2d + area2_2d

# Understatement:
# How much does measuring from above understate their combined sloping surface area in percentage terms?
# Understatement = (total_3d - total_2d) / total_3d * 100
understate_pct_of_3d = ((total_3d - total_2d) / total_3d) * 100.0
understate_pct_of_2d = ((total_3d - total_2d) / total_2d) * 100.0

# Solar peak capacity: 60% of coordinate-derived roof surface at 200 Wp / m^2
peak_kwp = (total_3d * 0.60 * 200.0) / 1000.0

print(f"Face 1: 3D Area = {area1_3d:.4f} m2, 2D Area = {area1_2d:.4f} m2, Tilt = {tilt1_deg:.2f}°")
print(f"Face 2: 3D Area = {area2_3d:.4f} m2, 2D Area = {area2_2d:.4f} m2, Tilt = {tilt2_deg:.2f}°")
print(f"Total 3D Surface Area = {total_3d:.4f} m2 -> {total_3d:.1f} m2")
print(f"Total 2D Plan Area    = {total_2d:.4f} m2 -> {total_2d:.1f} m2")
print(f"Understatement relative to 3D area: {understate_pct_of_3d:.2f}% (or {understate_pct_of_3d:.1f}%)")
print(f"Understatement relative to 2D area: {understate_pct_of_2d:.2f}% (or {understate_pct_of_2d:.1f}%)")
print(f"Peak Capacity: {peak_kwp:.4f} kWp -> {peak_kwp:.2f} kWp (or {peak_kwp:.1f} kWp)")
