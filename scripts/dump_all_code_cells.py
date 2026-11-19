#!/usr/bin/env python3
import json

with open("/home/syed/PhD/Zindigi_Cities/StarterNotebook.ipynb") as f:
    nb = json.load(f)

for i, c in enumerate(nb["cells"]):
    if c["cell_type"] == "code":
        print(f"=== Code Cell {i} ===")
        src = "".join(c["source"])
        print(src)
        print()
