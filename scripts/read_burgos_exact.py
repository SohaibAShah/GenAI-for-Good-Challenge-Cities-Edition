with open("sources/SRC_c0d5c6198792__burgos.html") as f:
    text = f.read()

import re
idx = text.find("431 bus stops in Burgos were assessed")
print(text[idx-100:idx+600])
