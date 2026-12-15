import json
import sys
from pathlib import Path
PROJECT_ROOT = Path("/home/syed/PhD/Zindi_Cities")
sys.path.insert(0, str(PROJECT_ROOT))
import pandas as pd

test_df = pd.read_csv("Test.csv")
row = test_df[test_df["ID"] == "953f38f1-f263-4aec-a6e7-38cc9885f292"].iloc[0]
sids = json.loads(row["Source_IDs"])
manifest = pd.read_csv("SourceManifest.csv")
src_info = manifest[manifest["Source_ID"].isin(sids)]
print("Sources for this case:")
for idx, s in src_info.iterrows():
    print(s["Source_ID"], s["File"], s["Original_File"])

# Let's inspect Analysis.md or similar source for the hypothetical inspection costs!
for idx, s in src_info.iterrows():
    fpath = PROJECT_ROOT / s["File"]
    if fpath.suffix.lower() in [".md", ".txt"]:
        print("\n--- Reading", fpath.name, "---")
        print(fpath.read_text(encoding="utf-8", errors="replace"))
