import json

with open('StarterNotebook.ipynb') as f:
    nb = json.load(f)

for cell in nb['cells']:
    src = ''.join(cell.get('source', []))
    if any(k in src.lower() for k in ['rubric', 'correctness', 'evidence_support', 'metric', 'scorer', 'ground_truth', 'evaluate']):
        print(f"=== Cell {cell.get('id')} ({cell.get('cell_type')}) ===")
        print(src)
        print("=" * 60)
