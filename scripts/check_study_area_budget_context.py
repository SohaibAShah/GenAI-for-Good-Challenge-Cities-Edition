import pandas as pd

df = pd.read_csv('Test.csv')
sub = df[df['Case_ID'] == '2d72a55e-622f-4fe2-9a4d-8d460e05ba97']
for idx, r in sub.iterrows():
    print("="*50)
    print("ID:", r['ID'])
    print("Q:", r['Question'])
    print("Context:\n", r['Context'])
