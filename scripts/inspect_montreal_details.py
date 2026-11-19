import pandas as pd
import pypdf

pdf_path = "sources/SRC_38ac8a9325e9__dictionary.pdf"
reader = pypdf.PdfReader(pdf_path)
for i, p in enumerate(reader.pages):
    print(f"\n--- PAGE {i+1} ---")
    print(p.extract_text())

coverage_path = "sources/SRC_802b7f615d88__coverage.csv"
df_cov = pd.read_csv(coverage_path)
print("\n--- COVERAGE.CSV FULL ---")
print(df_cov.to_string())

north_path = "sources/SRC_ed743ed98277__north.csv"
df_north = pd.read_csv(north_path, low_memory=False)
print("\n--- NORTH COORD CHECK ---")
print("X non-null count:", df_north["X"].notna().sum())
print("Y non-null count:", df_north["Y"].notna().sum())

outremont_path = "sources/SRC_18ad7d6486a3__outremont.csv"
df_out = pd.read_csv(outremont_path, nrows=5)
print("\n--- OUTREMONT SAMPLE ---")
print(df_out.columns.tolist())
print(df_out.head())
