import pandas as pd

df = pd.read_csv("Test.csv")
print(f"Columns: {df.columns.tolist()}")
print(f"Total questions: {len(df)}")
print(f"Unique cases: {df['Case_ID'].nunique()}")
case_counts = df['Case_ID'].value_counts()
print(f"Cases with >= 4 questions: {(case_counts >= 4).sum()} (covering {case_counts[case_counts >= 4].sum()} questions)")
print(f"Cases with >= 3 questions: {(case_counts >= 3).sum()} (covering {case_counts[case_counts >= 3].sum()} questions)")
print(f"Cases with >= 2 questions: {(case_counts >= 2).sum()} (covering {case_counts[case_counts >= 2].sum()} questions)")
print(f"Cases with 1 question: {(case_counts == 1).sum()}")

print("\n--- Distribution by Domain ---")
print(df['Domain'].value_counts())

print("\n--- Top 30 Cases ---")
source_col = 'Sources' if 'Sources' in df.columns else ('Source_Files' if 'Source_Files' in df.columns else None)
for case_id, count in case_counts.head(30).items():
    sub = df[df['Case_ID'] == case_id]
    domain = sub['Domain'].iloc[0]
    sources = sub[source_col].iloc[0] if source_col else 'N/A'
    sample_q = sub['Question'].iloc[0][:80]
    print(f"{case_id} ({count} Qs, {domain}): {sample_q}...")

