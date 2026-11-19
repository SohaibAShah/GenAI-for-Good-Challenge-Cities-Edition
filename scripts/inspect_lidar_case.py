import pandas as pd
import json

df = pd.read_csv('Test.csv')
sub = df[df['Case_ID'] == '614abd90-aa8a-4281-bfd0-abd039650ce5']
sids = json.loads(sub.iloc[0]['Source_IDs'])

manifest = pd.read_csv('SourceManifest.csv')
for sid in sids:
    row = manifest[manifest['Source_ID'] == sid]
    print(sid, row['Original_File'].values[0] if len(row) > 0 else '', row['File'].values[0] if len(row) > 0 else '')
