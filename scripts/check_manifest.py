#!/usr/bin/env python3
import pandas as pd
from pathlib import Path

ROOT = Path("/home/syed/PhD/Zindigi_Cities/data/raw")
manifest = pd.read_csv(ROOT / "SourceManifest.csv")

print("Archives in manifest:")
print(manifest['Archive'].value_counts(dropna=False))

print("\nFiles in manifest that are large or not in SourceMaterials.zip:")
non_zip = manifest[manifest['Archive'] != 'SourceMaterials.zip']
print(f"Non-zip sources: {len(non_zip)}")
if len(non_zip) > 0:
    print(non_zip[['Source_ID', 'File', 'Archive', 'Bytes']].head(10))

src_3dbag = manifest[manifest['Source_ID'].str.contains('535ab8cab643', na=False)]
print("\n3dbag source info:")
print(src_3dbag[['Source_ID', 'File', 'Archive', 'Bytes', 'Source_URL']])
