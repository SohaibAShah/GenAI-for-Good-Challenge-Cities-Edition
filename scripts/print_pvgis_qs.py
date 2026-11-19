import pandas as pd

df = pd.read_csv("Test.csv")
pvgis_cases = df[df['Case_ID'].isin(['release-and-coverage', 'service-reporting'])]
for idx, r in pvgis_cases.iterrows():
    print(f"\n[{r['ID']}] ({r['Case_ID']}) Q:\n{r['Question']}")
