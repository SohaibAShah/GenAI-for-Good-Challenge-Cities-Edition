#!/usr/bin/env python3
import pandas as pd
from pathlib import Path

ROOT = Path("/home/syed/PhD/Zindigi_Cities/data/raw")
sources = pd.read_csv(ROOT / "SourceManifest.csv")

total_bytes = sources['Bytes'].astype(int).sum()
print(f"Total files in SourceManifest: {len(sources)}")
print(f"Total uncompressed bytes in SourceManifest: {total_bytes / (1024*1024):.2f} MB ({total_bytes / (1024*1024*1024):.2f} GB)")

# Find the largest files in manifest
sources_sorted = sources.sort_values(by='Bytes', ascending=False)
print("\nTop 10 largest files:")
print(sources_sorted[['Source_ID', 'File', 'Bytes', 'Archive']].head(10))
