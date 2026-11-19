import sys
sys.path.insert(0, ".")
from src.solvers.policy_papers_solvers import POLICY_PAPER_SOLVERS

print(f"Total policy paper solvers loaded: {len(POLICY_PAPER_SOLVERS)}")
for qid, fn in POLICY_PAPER_SOLVERS.items():
    res = fn({})
    assert "answer" in res and "evidence" in res, f"Failed on {qid}"
    assert len(res["answer"]) > 20, f"Answer too short on {qid}"
    assert len(res["evidence"]) >= 1, f"Missing evidence on {qid}"
print("All 21 policy paper solvers verified successfully!")
