import laspy
import numpy as np

with laspy.open("sources/SRC_f0fbee606ae6__survey.laz") as f:
    las = f.read()

total_pts = len(las.x)
class_pts = np.array(las.classification)

c2 = np.sum(class_pts == 2)
c9 = np.sum(class_pts == 9)
c21 = np.sum(class_pts == 21)

pct_c2 = (c2 / total_pts) * 100.0

print(f"Total points in file: {total_pts:,}")
print(f"Code 2 count: {c2:,}")
print(f"Code 9 count: {c9:,}")
print(f"Code 21 count: {c21:,}")
print(f"Code 2 percentage: {pct_c2:.2f}% (exact: {pct_c2}%)")
