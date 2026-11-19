import pandas as pd

df = pd.read_csv('Test.csv')
cases = [
    '4726d820-79a5-4f18-9a90-a2afd7c5119a', 
    'fa50a0da-c943-4d56-9859-fc3192228005', 
    '916bd8b6-6546-4d04-824c-fd5a11acee06', 
    'faf1c589-e2d0-4bb1-b478-3eaea78c88f4'
]
sub = df[df['Case_ID'].isin(cases)]
for cid, grp in sub.groupby('Case_ID'):
    print('='*70)
    print(f'CASE: {cid} ({grp["Domain"].iloc[0]})')
    for idx, r in grp.iterrows():
        print('-'*50)
        print(f'ID: {r["ID"]}')
        print(f'Q: {r["Question"]}')
        print(f'Context:\n{r["Context"]}')
