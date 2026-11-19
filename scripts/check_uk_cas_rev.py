import pandas as pd

df = pd.read_csv('Test.csv')
sub = df[df['Case_ID'] == 'dc2a527e-c06e-4bde-8c05-f21f68bf34b1']
for idx, r in sub.iterrows():
    print("="*50)
    print("ID:", r['ID'])
    print("Q:", r['Question'])
    print("Context:\n", r['Context'])
