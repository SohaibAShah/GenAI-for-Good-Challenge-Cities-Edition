import pandas as pd
df = pd.read_csv("Test.csv")
sub = df[df['Case_ID'] == '680ac4ff-b399-49ec-8f79-2fff6dc64af8']
for idx, r in sub.iterrows():
    print(f"\n[{r['ID']}] Q: {r['Question']}")
