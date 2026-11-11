#!/usr/bin/env python3
import json
from pathlib import Path

nb_path = Path("/home/syed/PhD/Zindigi_Cities/StarterNotebook.ipynb")
with open(nb_path, "r", encoding="utf-8") as f:
    nb = json.load(f)

print(f"Total cells: {len(nb['cells'])}")
for idx, cell in enumerate(nb['cells']):
    cell_type = cell['cell_type']
    source = "".join(cell['source'])
    if any(k in source.lower() for k in ['sourcematerials', 'download', 'sources', 'zip', 'extract', 'model', 'sample']):
        print(f"\n--- Cell {idx} ({cell_type}) ---")
        print(source[:500])
