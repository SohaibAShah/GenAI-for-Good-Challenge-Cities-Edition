import pandas as pd
import json

df = pd.read_csv('Test.csv')
sub = df[df['Case_ID'] == 'berlin-decisions-and-documentation']
sids = json.loads(sub.iloc[0]['Source_IDs'])

manifest = pd.read_csv('SourceManifest.csv')
for sid in sids:
    row = manifest[manifest['Source_ID'] == sid]
    print(sid, row['Original_File'].values[0] if len(row) > 0 else '', row['Licence'].values[0] if len(row) > 0 else '', row['Licence_URL'].values[0] if len(row) > 0 else '')
