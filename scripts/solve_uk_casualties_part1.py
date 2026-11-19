import pandas as pd
import numpy as np

print("Loading UK STATS19 CSVs...")
col_df = pd.read_csv("sources/SRC_e2c1af58e0f2__dft-road-casualty-statistics-collision-2025.csv", low_memory=False)
cas_df = pd.read_csv("sources/SRC_65a39d9d2386__dft-road-casualty-statistics-casualty-2025.csv", low_memory=False)
veh_df = pd.read_csv("sources/SRC_a1c476447c98__dft-road-casualty-statistics-vehicle-2025.csv", low_memory=False)

print(f"Collisions: {len(col_df)} rows, cols: {col_df.columns.tolist()[:8]}")
print(f"Casualties: {len(cas_df)} rows, cols: {cas_df.columns.tolist()[:8]}")
print(f"Vehicles:   {len(veh_df)} rows, cols: {veh_df.columns.tolist()[:8]}")

# Let's check police force codes:
# Metropolitan Police force code?
# Usually 1 is Metropolitan Police! Let's check police_force column in collision.
if 'police_force' in col_df.columns:
    print("Police forces in collision:\n", col_df['police_force'].value_counts().head(10))
