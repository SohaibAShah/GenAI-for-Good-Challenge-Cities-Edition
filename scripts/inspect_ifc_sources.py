#!/usr/bin/env python3
import pandas as pd
from pathlib import Path

sm = pd.read_csv("SourceManifest.csv")
sids = ["SRC_9d189c949620", "SRC_2b362a842800", "SRC_465d7f4ecc93", "SRC_cac67f78bb13",
        "SRC_e461db035eba", "SRC_179f38e05b94", "SRC_a499bf6a5ce6", "SRC_4777e72e4288", "SRC_98d8b66003b6", "SRC_d06cdc5bef2e", "SRC_5c706a161653", "SRC_26d049dc8687", "SRC_dd4d119167a0", "SRC_9d999a4195e2", "SRC_d7a61e0acc5f", "SRC_acc30d17ad8d"]

for sid in sids:
    r = sm[sm['Source_ID'] == sid]
    if len(r) > 0:
        print(sid, '-->', r['File'].iloc[0], '|', r['Original_File'].iloc[0])
