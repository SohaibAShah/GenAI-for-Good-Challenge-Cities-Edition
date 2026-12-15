import json
import re

with open("StarterNotebook.ipynb") as f:
    nb = json.load(f)

for i, c in enumerate(nb["cells"]):
    src = "".join(c.get("source", []))
    if any(k in src.lower() for k in ["prompt", "judge", "rubric", "evaluation", "system_prompt"]):
        print(f"=== Cell {i} ({c.get('cell_type')}) ===")
        print(src)
        print("=" * 60)
