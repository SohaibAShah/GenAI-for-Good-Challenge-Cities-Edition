import json

with open("StarterNotebook.ipynb") as f:
    nb = json.load(f)

for i, c in enumerate(nb["cells"]):
    src = "".join(c.get("source", []))
    print(f"\n================ CELL {i} ({c.get('cell_type')}) ================")
    print(src)
