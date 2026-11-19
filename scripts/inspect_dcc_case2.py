import pandas as pd
import json

df = pd.read_csv('SourceManifest.csv')
for sid in ['SRC_a9426f7d7b10', 'SRC_9478c20ac637', 'SRC_36c9e32d5795']:
    row = df[df['Source_ID'] == sid]
    print(sid, row['Original_File'].values[0] if len(row) > 0 else '', row['File'].values[0] if len(row) > 0 else '')

test_df = pd.read_csv('Test.csv')
sub = test_df[test_df['Case_ID'] == '1c20a970-8f6c-4413-b965-4875acca0d1e']
print(f"\nCase questions count: {len(sub)}")
for idx, r in sub.iterrows():
    print(f"[{r['ID']}] {r['Question']}")
