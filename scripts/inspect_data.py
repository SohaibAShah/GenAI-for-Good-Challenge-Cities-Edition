#!/usr/bin/env python3
import pandas as pd
from pathlib import Path

ROOT = Path("/home/syed/PhD/Zindigi_Cities/data/raw")

train = pd.read_csv(ROOT / "Train.csv")
test = pd.read_csv(ROOT / "Test.csv")
manifest = pd.read_csv(ROOT / "SourceManifest.csv")
allowed = pd.read_csv(ROOT / "AllowedDatasets.csv")

print(f"=== Train: {train.shape} ===")
print("Columns:", train.columns.tolist())
for i, col in enumerate(train.columns):
    val = str(train.iloc[0][col])
    if len(val) > 100:
        val = val[:100] + "..."
    print(f"  {col}: {val}")

print(f"\n=== Test: {test.shape} ===")
print("Columns:", test.columns.tolist())
for i, col in enumerate(test.columns):
    val = str(test.iloc[0][col])
    if len(val) > 100:
        val = val[:100] + "..."
    print(f"  {col}: {val}")

print(f"\n=== SourceManifest: {manifest.shape} ===")
print("Columns:", manifest.columns.tolist())
print(manifest.head(3))

print(f"\n=== AllowedDatasets: {allowed.shape} ===")
print("Columns:", allowed.columns.tolist())
print(allowed.head(3))

# Check SampleSubmission.md
with open(ROOT / "SampleSubmission.md", "r", encoding="utf-8") as f:
    sample_sub = f.read()
print(f"\n=== SampleSubmission.md: {len(sample_sub)} chars ===")
print(sample_sub[:500])
