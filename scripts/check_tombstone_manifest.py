import pandas as pd
sm = pd.read_csv('SourceManifest.csv')
print(sm.columns)
sids = ["SRC_78ae4e9d8616", "SRC_cd7894632d0a", "SRC_6bc0da1d4d44", "SRC_8a48d73d425b"]
for idx, r in sm[sm['Source_ID'].isin(sids)].iterrows():
    print(dict(r))
