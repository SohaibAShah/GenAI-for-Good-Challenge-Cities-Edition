import json
import pandas as pd

train = pd.read_csv("Train.csv")
print(f"Total train rows: {len(train)}")

lens = []
for idx, row in train.iterrows():
    ev = json.loads(row["Evidence"])
    lens.append(len(ev))

s = pd.Series(lens)
print("Evidence count distribution in Train.csv:")
print(s.value_counts().sort_index())

print("\n--- Examples of multi-bullet evidence in Train.csv ---")
multi_examples = train[s > 1].head(5)
for idx, row in multi_examples.iterrows():
    print(f"\nID: {row['ID']} | Domain: {row['Domain']}")
    print(f"Question: {row['Question']}")
    print(f"Answer: {row['Answer']}")
    ev = json.loads(row["Evidence"])
    print("Evidence:")
    for e in ev:
        print(f"  - {e}")

print("\n--- Examples of single-bullet evidence in Train.csv ---")
single_examples = train[s == 1].head(5)
for idx, row in single_examples.iterrows():
    print(f"\nID: {row['ID']} | Domain: {row['Domain']}")
    print(f"Question: {row['Question']}")
    print(f"Answer: {row['Answer']}")
    ev = json.loads(row["Evidence"])
    print("Evidence:")
    for e in ev:
        print(f"  - {e}")
