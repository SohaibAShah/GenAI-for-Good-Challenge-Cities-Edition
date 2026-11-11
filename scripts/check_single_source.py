#!/usr/bin/env python3
import pandas as pd
from pathlib import Path

ROOT = Path("/home/syed/PhD/Zindigi_Cities/data/raw")
sources = pd.read_csv(ROOT / "SourceManifest.csv")

row = sources[sources['Source_ID'] == 'SRC_535ab8cab643'].iloc[0]
for k, v in row.items():
    print(f"{k}: {v}")
