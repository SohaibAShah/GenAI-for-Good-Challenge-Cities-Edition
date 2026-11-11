#!/usr/bin/env python3
import json
from pathlib import Path

nb_path = Path("/home/syed/PhD/Zindigi_Cities/StarterNotebook.ipynb")
with open(nb_path, "r", encoding="utf-8") as f:
    nb = json.load(f)

for i in [1, 2, 3, 5, 6, 7, 8, 9]:
    if i < len(nb['cells']):
        print(f"=== CELL {i} ({nb['cells'][i]['cell_type']}) ===")
        print("".join(nb['cells'][i]['source']))
