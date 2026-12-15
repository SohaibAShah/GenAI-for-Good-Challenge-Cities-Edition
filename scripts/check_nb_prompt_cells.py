import json

with open("StarterNotebook.ipynb") as f:
    nb = json.load(f)

for i in [10, 11, 12]:
    c = nb["cells"][i]
    print(f"=== Cell {i} ({c.get('cell_type')}) ===")
    print("".join(c.get("source", [])))
