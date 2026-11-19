import json
from pathlib import Path

nb_path = Path("StarterNotebook.ipynb")
if nb_path.exists():
    with open(nb_path) as f:
        nb = json.load(f)
    print("Notebook cells:", len(nb.get("cells", [])))
    for c in nb.get("cells", []):
        src = "".join(c.get("source", []))
        if any(w in src.lower() for w in ["eval", "score", "rubric", "metric", "judge"]):
            print("--- CELL ---")
            print(src[:600])
