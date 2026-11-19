import re
from pathlib import Path

files = [
    ("src/solvers/helsinki_graph_solvers.py", "helsinki_graph_solver"),
    ("src/solvers/certificates_solvers.py", "certificates_solver"),
    ("src/solvers/pvgis_solvers.py", "pvgis_solver"),
    ("src/solvers/study_areas_solvers.py", "study_areas_solver"),
    ("src/solvers/uk_casualties_revisions_solvers.py", "uk_casualties_revisions_solver"),
    ("src/solvers/dlr_dcc_tree_solvers.py", "dlr_dcc_tree_solver")
]

for fpath, sname in files:
    p = Path(fpath)
    text = p.read_text(encoding="utf-8")
    # Replace 'return {"answer": ans, "evidence": evidence}'
    text = re.sub(
        r'return\s*\{\s*"answer"\s*:\s*ans\s*,\s*"evidence"\s*:\s*evidence\s*\}',
        f'return {{"answer": ans, "citations": evidence, "evidence": evidence, "solver": "{sname}"}}',
        text
    )
    p.write_text(text, encoding="utf-8")
    print(f"Standardized {fpath}")
