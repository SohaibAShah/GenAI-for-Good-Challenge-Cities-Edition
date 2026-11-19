with open("sources/SRC_c0d5c6198792__burgos.html") as f:
    text = f.read()

import re
matches = re.findall(r".{0,100}(?:flow|checklist|identification|excluded|without any).{0,100}", text, re.IGNORECASE)
for m in matches[:20]:
    print("MATCH:", m.strip())
