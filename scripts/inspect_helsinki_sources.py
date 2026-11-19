import pandas as pd

sm = pd.read_csv('SourceManifest.csv')
sids = ['SRC_fe6123dfaea6', 'SRC_022c9f4ad7d0', 'SRC_37c01579003b', 'SRC_cf3491f58108']
for _, r in sm[sm['Source_ID'].isin(sids)].iterrows():
    print(f"{r['Source_ID']}: File={r['File']}, Original_File={r['Original_File']}")
