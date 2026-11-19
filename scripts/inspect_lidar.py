import json
from PIL import Image
import numpy as np

print("--- Analysis.md ---")
try:
    with open("sources/SRC_965feae5515b__Analysis.md", "r", encoding="utf-8") as f:
        print(f.read()[:1000])
except Exception as e:
    print(e)

# Find exact files for case 30aee590
import pandas as pd
df = pd.read_csv("Test.csv")
manifest = pd.read_csv("SourceManifest.csv", keep_default_na=False)
sources_by_id = manifest.set_index("Source_ID").to_dict("index")

sub = df[df['Case_ID'] == '30aee590-3019-4ca5-9081-645d65efde22']
sids = eval(sub['Source_IDs'].iloc[0])
for s in sids:
    print(f"SID {s}: {sources_by_id.get(s, {}).get('File')}")
