import re
import sys
from pathlib import Path
PROJECT_ROOT = Path("/home/syed/PhD/Zindi_Cities")
sys.path.insert(0, str(PROJECT_ROOT))

with open("src/solvers/case_solvers.py") as f:
    text = f.read()

# Find all returned answers in case_solvers.py
answers = re.findall(r'ans\s*=\s*(?:f?"([^"]+)"|f?\'([^\']+)\')', text)
for a in answers:
    s = a[0] or a[1]
    if len(s) > 20:
        print("Found answer:", s[:100])
