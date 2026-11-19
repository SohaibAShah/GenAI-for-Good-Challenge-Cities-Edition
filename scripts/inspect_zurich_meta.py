import json
from pathlib import Path

for name in ['SRC_a906ac21f742__register-metadata.json', 'SRC_9695810b87c3__inventory-metadata.json', 'SRC_48dbc4d94819__tree-parts-count.xml']:
    p = Path('sources') / name
    print(f"=== {name} ===")
    content = p.read_text(encoding='utf-8')
    print(content[:800])
    print("\n" + "="*50)
