#!/usr/bin/env python3
import re
from pathlib import Path

ifc_path = Path("/home/syed/PhD/Zindigi_Cities/sources/SRC_9d189c949620__1807_EP_AR_v18.ifc")

print("Checking header...")
with open(ifc_path, "r", encoding="utf-8", errors="ignore") as f:
    for i in range(50):
        line = f.readline()
        if "FILE_SCHEMA" in line or "SCHEMA" in line or "ISO" in line:
            print("Header line:", line.strip())

# Let's search units
print("\nSearching units...")
with open(ifc_path, "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        if "IFCSIUNIT" in line or "IFCUNITASSIGNMENT" in line or "IFCMEASUREWITHOFFSET" in line:
            print(line.strip())
        if "IFCBUILDINGSTOREY" in line:
            print("Storey:", line.strip())
