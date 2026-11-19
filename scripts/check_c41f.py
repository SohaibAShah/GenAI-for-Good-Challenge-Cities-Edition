import pandas as pd
import json

df = pd.read_csv('Test.csv')
sub = df[df['Case_ID'] == 'c41f5406-af9c-434d-a831-275756218c94']
print(f"CASE: c41f5406-af9c-434d-a831-275756218c94 ({len(sub)} Qs)")
for _, r in sub.iterrows():
    print(f"  ID: {r['ID']}")
    print(f"  Q: {r['Question']}")
    print(f"  Sources: {r['Source_IDs']}")
