#!/usr/bin/env python3
import pandas as pd
from pathlib import Path

root = Path('/home/syed/PhD/Zindigi_Cities/sources')
hm_file = list(root.glob('*historic-monthly.csv'))[0]
df = pd.read_csv(hm_file)
print(df)

# Q1: 2008 column
months_df = df.iloc[:12] # exclude Totals row if 13 rows
print("\n--- 2008 ---")
pop_2008 = months_df['2008'].dropna()
print(f"Populated months 2008: {len(pop_2008)}")
print(f"Total 2008: {pop_2008.sum():,.0f}")

# Q2: 2010 total
print("\n--- 2010 ---")
pop_2010 = months_df['2010'].dropna()
sum_2010 = pop_2010.sum()
totals_row_2010 = df.iloc[12]['2010']
print(f"Recomputed 2010 total: {sum_2010:,.0f}")
print(f"Totals row in CSV:     {totals_row_2010}")
print(f"Agrees: {sum_2010 == float(totals_row_2010)}")

# Q3: Peak month 2009 vs 2010
print("\n--- Peaks ---")
peak_idx_2009 = months_df['2009'].astype(float).idxmax()
peak_idx_2010 = months_df['2010'].astype(float).idxmax()
print(f"2009 peak: {months_df.iloc[peak_idx_2009]['Unnamed: 0']} ({months_df.iloc[peak_idx_2009]['2009']})")
print(f"2010 peak: {months_df.iloc[peak_idx_2010]['Unnamed: 0']} ({months_df.iloc[peak_idx_2010]['2010']})")

# Q6: Jan-Apr 2010 vs 2011
print("\n--- Jan-Apr 2010 vs 2011 ---")
jan_apr_2010 = months_df.iloc[:4]['2010'].astype(float).sum()
jan_apr_2011 = months_df.iloc[:4]['2011'].astype(float).sum()
diff_jan_apr = jan_apr_2011 - jan_apr_2010
pct_jan_apr = (diff_jan_apr / jan_apr_2010) * 100.0
print(f"Jan-Apr 2010: {jan_apr_2010:,.0f}")
print(f"Jan-Apr 2011: {jan_apr_2011:,.0f}")
print(f"Percentage change: {pct_jan_apr:.2f}%")
