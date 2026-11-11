#!/usr/bin/env python3
import zipfile
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
DATA_DIR = PROJECT_ROOT / "data/raw"
SOURCES_DIR = PROJECT_ROOT / "sources"

archive = DATA_DIR / "SourceMaterials.zip"
print(f"Checking archive: {archive}")
print(f"Is zipfile: {zipfile.is_zipfile(archive)}")

manifest = pd.read_csv(DATA_DIR / "SourceManifest.csv", keep_default_na=False)
expected_files = dict(zip(manifest.File, manifest.Bytes.astype(int)))

with zipfile.ZipFile(archive) as bundle:
    names = bundle.namelist()
    print(f"Archive entries count: {len(names)}")
    print(f"Expected files count in manifest: {len(expected_files)}")
    print(f"Set match: {set(names) == set(expected_files)}")
    
    print("Extracting archive into", PROJECT_ROOT)
    bundle.extractall(PROJECT_ROOT)

print(f"Extracted successfully!")
extracted_sources = list((PROJECT_ROOT / "sources").glob("*"))
print(f"Files now in sources/: {len(extracted_sources)}")
