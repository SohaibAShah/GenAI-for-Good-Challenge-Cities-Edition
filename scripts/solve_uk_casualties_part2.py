import pandas as pd
import numpy as np
from datetime import datetime

print("Loading datasets...")
col_df = pd.read_csv("sources/SRC_e2c1af58e0f2__dft-road-casualty-statistics-collision-2025.csv", low_memory=False)
cas_df = pd.read_csv("sources/SRC_65a39d9d2386__dft-road-casualty-statistics-casualty-2025.csv", low_memory=False)
veh_df = pd.read_csv("sources/SRC_a1c476447c98__dft-road-casualty-statistics-vehicle-2025.csv", low_memory=False)

# =========================================================================
# Case 1: 37be534c-c365-45b5-9860-cefa99d5e160 (Calendar and clock)
# =========================================================================
print("\n" + "="*50 + "\nCASE: 37be534c-c365-45b5-9860-cefa99d5e160\n" + "="*50)

# Q1: Metropolitan Police area (police_force == 1)
# collisions dated Sunday between 00:00 inclusive and 02:00 exclusive
met_col = col_df[col_df['police_force'] == 1].copy()
# day_of_week: 1 = Sunday, 2 = Monday, ..., 7 = Saturday
# Let's verify day_of_week coding in STATS19:
# Usually 1 = Sunday. Let's check.
print("day_of_week value counts in Met:\n", met_col['day_of_week'].value_counts())

# Filter for Sunday and time 00:00 to 01:59
# time format is HH:MM
met_col['time_clean'] = met_col['time'].astype(str)
sun_early = met_col[(met_col['day_of_week'] == 1) & (met_col['time_clean'] >= '00:00') & (met_col['time_clean'] < '02:00')]
print(f"Q1: Met collisions on Sunday 00:00-02:00: {len(sun_early)}")

# Q2: Met collisions on 30 March 2025 (clock-change weekend)
# Date formats in collision: let's inspect
print("Date samples in Met:", met_col['date'].head(5).tolist())
# Filter for 30/03/2025 or 2025-03-30
c_30mar = met_col[met_col['date'].str.contains('30/03/2025|2025-03-30', na=False)]
print(f"Q2: Met collisions on 30 March 2025: {len(c_30mar)}")

# Q3: Dates 03/04/2025 and 04/03/2025
# In UK format (DD/MM/YYYY), 03/04/2025 is 3 April 2025, and 04/03/2025 is 4 March 2025
c_0304 = met_col[met_col['date'] == '03/04/2025']
c_0403 = met_col[met_col['date'] == '04/03/2025']
print(f"Q3: 03/04/2025 (3 April 2025): {len(c_0304)} collisions; 04/03/2025 (4 March 2025): {len(c_0403)} collisions")

# Q4: Check day_of_week code against actual calendar date across ALL GB collisions
# In STATS19: 1 = Sunday, 2 = Monday, ..., 7 = Saturday
# Let's parse date and compare
parsed_dates = pd.to_datetime(col_df['date'], format='%d/%m/%Y', errors='coerce')
# Python weekday(): Monday=0, Tuesday=1, ..., Sunday=6
# So STATS19 day_of_week = (python_weekday + 1) % 7 + 1?
# If Sunday: python=6 -> (6 + 1)%7 + 1 = 1.
# If Monday: python=0 -> (0 + 1)%7 + 1 = 2.
# If Saturday: python=5 -> (5 + 1)%7 + 1 = 7.
expected_dow = (parsed_dates.dt.weekday + 1) % 7 + 1
dow_mismatch = (col_df['day_of_week'] != expected_dow).sum()
print(f"Q4: GB collision day_of_week mismatches: {dow_mismatch} out of {len(col_df)}")

# =========================================================================
# Case 2: c243b433-5043-4e91-849e-276bd89b4a12 (West Midlands child-casualty)
# =========================================================================
print("\n" + "="*50 + "\nCASE: c243b433-5043-4e91-849e-276bd89b4a12\n" + "="*50)

# Police force 20: West Midlands
wm_cols = col_df[col_df['police_force'] == 20]
wm_col_indices = set(wm_cols['collision_index'])
wm_cas = cas_df[cas_df['collision_index'].isin(wm_col_indices)].copy()
print(f"West Midlands collisions: {len(wm_cols)}, casualties: {len(wm_cas)}")

# Q1: Under 16 casualties (age >= 0 and age < 16), missing (-1 or NaN), age == 0
u16 = wm_cas[(wm_cas['age_of_casualty'] >= 0) & (wm_cas['age_of_casualty'] < 16)]
age_missing = wm_cas[(wm_cas['age_of_casualty'] < 0) | (wm_cas['age_of_casualty'].isna())]
age_zero = wm_cas[wm_cas['age_of_casualty'] == 0]
print(f"Q1: Under 16 casualties: {len(u16)}, Age missing: {len(age_missing)}, Age == 0: {len(age_zero)}")

# Q2: Percentage under 16
# Denominator 1: all casualties
pct_all = (len(u16) / len(wm_cas)) * 100.0
# Denominator 2: known ages (age >= 0)
known_ages = wm_cas[wm_cas['age_of_casualty'] >= 0]
pct_known = (len(u16) / len(known_ages)) * 100.0
print(f"Q2: Under 16 % of all casualties: {pct_all:.2f}%, % of known ages: {pct_known:.2f}%")

# Q3: Weekday time windows in methods note
# Let's inspect methods note for time windows (usually school commute windows: morning 07:30-09:00 or 08:00-09:00, afternoon 15:00-16:30 or 15:00-17:00?)
# Let's check text file or inspect
