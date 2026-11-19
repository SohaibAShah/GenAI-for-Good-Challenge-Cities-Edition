import pandas as pd

df = pd.read_csv("Test.csv")
cases = ['3565a04c-5d38-4337-9bde-547463fd8aae', 'e938ae60-3a97-46cb-bede-a2c5d423e1b1', '2f81e412-edbc-43df-b3a9-5f02cb449b99', 'fab52e51-0d1a-4b0c-8b6a-d9ef5c805c16']

sub = df[df['Case_ID'].isin(cases)]
for idx, r in sub.iterrows():
    print(f"\n[{r['ID']}] ({r['Case_ID']}) Q:\n{r['Question']}")
