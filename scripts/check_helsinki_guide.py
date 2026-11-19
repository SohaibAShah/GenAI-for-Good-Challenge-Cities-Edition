import pandas as pd
import sqlite3
import json

df = pd.read_csv("Test.csv")
manifest = pd.read_csv("SourceManifest.csv", keep_default_na=False)
sources_by_id = manifest.set_index("Source_ID").to_dict("index")

sub = df[df['Case_ID'] == '2baaf3b9-6b10-4c33-8bcd-841002597ba4']
sids = eval(sub['Source_IDs'].iloc[0])
for s in sids:
    print(f"SID {s}: {sources_by_id.get(s, {}).get('File')}")
    if "SourceGuide" in sources_by_id.get(s, {}).get('File', ''):
        with open(sources_by_id[s]['File'], 'r', encoding='utf-8') as f:
            print("--- SourceGuide Content ---")
            print(f.read())
