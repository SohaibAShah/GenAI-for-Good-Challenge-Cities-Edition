import pandas as pd

df = pd.read_csv('Test.csv')
sub = df[df['Case_ID'] == 'ccc3352c-9645-457f-8cfa-00f2cba6a0c3']
for idx, r in sub.iterrows():
    print("="*50)
    print("ID:", r['ID'])
    print("Q:", r['Question'])
    print("Context:\n", r['Context'])
