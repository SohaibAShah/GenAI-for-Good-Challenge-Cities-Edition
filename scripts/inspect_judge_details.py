import json

with open("StarterNotebook.ipynb") as f:
    nb = json.load(f)

for i, c in enumerate(nb["cells"]):
    src = "".join(c.get("source", []))
    if any(k in src.lower() for k in ["prompt", "judge", "locator", "evidence", "sample_submission", "element", "validation"]):
        print(f"=== Cell {i} ({c.get('cell_type')}, id={c.get('id')}) ===")
        print(src[:1000])
        print("=" * 60)
