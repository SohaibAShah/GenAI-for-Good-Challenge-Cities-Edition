import re
from pathlib import Path

solvers_dir = Path("src/solvers")
for pyfile in sorted(solvers_dir.glob("*.py")):
    text = pyfile.read_text(encoding="utf-8")
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if "SRC_" in line:
            # Check if there is & or comma between SRC_ IDs
            if re.search(r"SRC_[a-f0-9]+.*[&,].*SRC_[a-f0-9]+", line):
                print(f"[{pyfile.name}:{i+1}] Multiple SIDs in one entry: {line.strip()}")
            if "«" in line or "»" in line or "α" in line:
                print(f"[{pyfile.name}:{i+1}] Special char: {line.strip()[:100]}")
