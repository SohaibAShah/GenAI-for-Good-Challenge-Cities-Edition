from pathlib import Path
import re

d5 = Path("submissions/sub_day5_high_precision.md").read_text(encoding="utf-8")
d6 = Path("submissions/sub_day6_high_precision.md").read_text(encoding="utf-8")
p = re.compile(r"## 0e42ae13-4308-4c6f-bac4-7bd52ffb0001\n\n(.*?)\n\n### Evidence", re.DOTALL)
print("D5:", p.findall(d5))
print("D6:", p.findall(d6))
