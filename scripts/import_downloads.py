#!/usr/bin/env python3
"""
Imports competition files from Windows Downloads folder into WSL project directory.
Extracts SourceMaterials.zip into sources/.
"""

import shutil
import zipfile
from pathlib import Path

DOWNLOADS_DIR = Path("/mnt/c/Users/ASUS/Downloads")
PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
RAW_DATA_DIR = PROJECT_ROOT / "data/raw"
SOURCES_DIR = PROJECT_ROOT / "sources"

FILES_TO_LOOK_FOR = [
    "Train.csv",
    "Test.csv",
    "SampleSubmission.md",
    "SourceManifest.csv",
    "SourceMaterials.zip",
    "StarterNotebook.ipynb"
]


def import_data():
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    SOURCES_DIR.mkdir(parents=True, exist_ok=True)

    print(f"[*] Scanning {DOWNLOADS_DIR} for competition files...")
    found_any = False

    for target in FILES_TO_LOOK_FOR:
        # Check direct or case-insensitive matches
        matches = list(DOWNLOADS_DIR.glob(target))
        if not matches:
            matches = [p for p in DOWNLOADS_DIR.iterdir() if p.name.lower() == target.lower()]

        if matches:
            src = matches[0]
            dst = RAW_DATA_DIR / target
            print(f"[+] Found {src.name} -> copying to {dst}")
            shutil.copy2(src, dst)
            found_any = True

            if target == "SourceMaterials.zip":
                print(f"[*] Extracting {dst} into {SOURCES_DIR}...")
                with zipfile.ZipFile(dst, 'r') as zip_ref:
                    zip_ref.extractall(SOURCES_DIR)
                print(f"[OK] Extracted SourceMaterials into {SOURCES_DIR}")
        else:
            print(f"[-] Not found yet in Downloads: {target}")

    if not found_any:
        print("\nNo competition files detected in Downloads.")
        print(f"Please download the competition files from:")
        print("https://zindi.world/competitions/GenAI-for-Good-Challenge/data")
    else:
        print("\n[OK] Import completed for detected files.")


if __name__ == "__main__":
    import_data()
