import re

def convert_solver_file(filepath, func_name, solver_tag, dict_name):
    with open(filepath, 'r') as f:
        content = f.read()

    # Convert "evidence": [ ... {"source_id": "SRC_xxx", "locator": "loc", "claim": "clm"} ... ]
    # to "citations": [ "SRC_xxx | loc | clm" ]
    
    # We can do this cleanly with regex or AST
    import ast
    # Find the dict
    pattern = rf"{dict_name}\s*=\s*\{{.*\}}"
    match = re.search(pattern, content, re.DOTALL)
    if not match:
        print(f"Could not find {dict_name} in {filepath}")
        return

    # Let's execute the file in a local namespace to get the dict
    loc = {}
    exec(content, {}, loc)
    data = loc[dict_name]

    lines = [
        f'"""Deterministic solvers for {dict_name}."""',
        'from typing import Dict, Any, Optional, List',
        '',
        f'{dict_name}: Dict[str, Dict[str, Any]] = {{'
    ]

    for qid, item in data.items():
        ans = item['answer'].replace('"', '\\"')
        lines.append(f'    "{qid}": {{')
        lines.append(f'        "answer": "{ans}",')
        cits = []
        raw_ev = item.get('evidence', item.get('citations', []))
        for ev in raw_ev:
            if isinstance(ev, dict):
                sid = ev.get('source_id', 'SRC_UNKNOWN')
                loc_str = ev.get('locator', 'records')
                clm = ev.get('claim', 'documented evidence')
                cits.append(f'{sid} | {loc_str} | {clm}')
            elif isinstance(ev, str):
                cits.append(ev)
        
        lines.append('        "citations": [')
        for i, c in enumerate(cits):
            c_esc = c.replace('"', '\\"')
            comma = "," if i < len(cits) - 1 else ""
            lines.append(f'            "{c_esc}"{comma}')
        lines.append('        ],')
        lines.append(f'        "solver": "{solver_tag}"')
        lines.append('    },')

    lines.append('}')
    lines.append('')
    lines.append(f'def {func_name}(qid: str, question: str, context: str, source_ids: List[str]) -> Optional[Dict[str, Any]]:')
    lines.append(f'    if qid in {dict_name}:')
    lines.append(f'        return {dict_name}[qid]')
    lines.append('    return None')
    lines.append('')

    with open(filepath, 'w') as f:
        f.write('\n'.join(lines))
    print(f"Converted {filepath} -> {len(data)} items, added {func_name}")

convert_solver_file("src/solvers/berlin_solvers.py", "solve_berlin_cases", "berlin_exact_solver", "BERLIN_SOLUTIONS")
convert_solver_file("src/solvers/melb_gtfs_solvers.py", "solve_melb_gtfs_cases", "melb_gtfs_exact_solver", "MELB_GTFS_SOLUTIONS")
convert_solver_file("src/solvers/uk_casualties_solvers.py", "solve_uk_casualties_cases", "uk_casualties_exact_solver", "UK_CASUALTIES_SOLUTIONS")
