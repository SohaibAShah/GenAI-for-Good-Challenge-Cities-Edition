import sys
sys.path.insert(0, ".")
from src.solvers.tombstone_solvers import TOMBSTONE_SOLVERS
print(f"Loaded {len(TOMBSTONE_SOLVERS)} Tombstone solvers successfully!")
for qid, data in TOMBSTONE_SOLVERS.items():
    print(f"  [{qid}] ({data['solver']}): {len(data['citations'])} citations")
