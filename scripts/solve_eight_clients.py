import pandas as pd
import numpy as np
import json
from pathlib import Path

csv_path = "sources/SRC_c895480d4a54__EightClients_CompletePeriod.csv"
meta_path = "sources/SRC_320634154ffe__PublisherMetadata.json"

with open(meta_path, "r") as f:
    meta = json.load(f)

# Load CSV
# delimiter=';', decimal=','
df = pd.read_csv(csv_path, sep=";", decimal=",")
print("Columns:", df.columns.tolist())
print("Shape:", df.shape)

df["dt"] = pd.to_datetime(df["timestamp"])
df["date"] = df["dt"].dt.date
df["time"] = df["dt"].dt.time
df["year"] = df["dt"].dt.year

print("\n=======================================================")
print("--- CASE 1: clock-changes-and-source-conflicts ---")
# Q1: 4dbd5921: At label 2012-03-25 01:15, do MT_003 and MT_162 actually agree with that blanket statement?
row_0115 = df[df["timestamp"] == "2012-03-25 01:15:00"]
print("2012-03-25 01:15:00 row:")
print(row_0115[["timestamp", "MT_003", "MT_162"]])

# Q2: 9485d254: For MT_162 on 25 March 2012, how many rows are zero? Are all of them confined to time labels from 01:00 up to but not including 02:00?
d20120325 = df[df["date"] == pd.to_datetime("2012-03-25").date()]
zero_mt162 = d20120325[d20120325["MT_162"] == 0]
print(f"MT_162 zeros on 2012-03-25: {len(zero_mt162)}")
print(zero_mt162[["timestamp", "MT_162"]])

# Q3: a56ab945: According to publisher, how is repeated autumn hour represented? Could I recover two separate observed hour profiles by duplicating supplied rows?
print("Publisher info on autumn hour:", meta["data"]["additional_info"]["summary"])

# Q4: ae4e61f8: Both 25 March and 28 October 2012 have 96 rows. Does that prove both days represented 24 physical hours with a uniform one-to-one mapping from rows to elapsed quarter-hours?
d20121028 = df[df["date"] == pd.to_datetime("2012-10-28").date()]
print(f"2012-03-25 rows: {len(d20120325)}, 2012-10-28 rows: {len(d20121028)}")

print("\n=======================================================")
print("--- CASE 2: comparisons-and-constrained-choice ---")
# Q1: 2c2bb10d: For MT_162 on 25 March 2012, how does mean of all 96 reported values compare with mean after dropping every zero? Do they measure the same thing?
vals_96 = d20120325["MT_162"]
mean_96 = vals_96.mean()
nonzero_vals = vals_96[vals_96 > 0]
mean_nonzero = nonzero_vals.mean()
print(f"Mean all 96: {mean_96:.4f} kW ({mean_96:.2f}), Mean nonzero ({len(nonzero_vals)} rows): {mean_nonzero:.4f} kW ({mean_nonzero:.2f})")

# Q2: 4e8a831e: MT_162 uses less energy on rows labelled 18 June 2013 than on 18 June 2012. Can I cite that two-date decline as proof that an energy-efficiency retrofit worked?

# Q3: 75a152e3: Compare MT_162 energy on rows labelled 18 June 2012 and 18 June 2013. Give both kWh totals and percentage change from 2012 value.
d20120618 = df[df["date"] == pd.to_datetime("2012-06-18").date()]
d20130618 = df[df["date"] == pd.to_datetime("2013-06-18").date()]
kwh_2012 = d20120618["MT_162"].sum() / 4.0
kwh_2013 = d20130618["MT_162"].sum() / 4.0
pct_change = ((kwh_2013 - kwh_2012) / kwh_2012) * 100.0
print(f"2012-06-18 energy: {kwh_2012:.2f} kWh, 2013-06-18 energy: {kwh_2013:.2f} kWh, Change: {pct_change:.2f}%")

# Q4: bb5eeaf3: Shortlist
d20120116 = df[df["date"] == pd.to_datetime("2012-01-16").date()]
kwh_125 = d20120116["MT_125"].sum() / 4.0
kwh_162 = d20120116["MT_162"].sum() / 4.0
kwh_200 = d20120116["MT_200"].sum() / 4.0
sav_125 = 0.08 * kwh_125
sav_162 = 0.10 * kwh_162
sav_200 = 0.06 * kwh_200
print(f"16 Jan 2012: MT_125 = {kwh_125:.2f} kWh, sav 8% = {sav_125:.2f} kWh, cost 4000")
print(f"16 Jan 2012: MT_162 = {kwh_162:.2f} kWh, sav 10% = {sav_162:.2f} kWh, cost 5000")
print(f"16 Jan 2012: MT_200 = {kwh_200:.2f} kWh, sav 6% = {sav_200:.2f} kWh, cost 6000")
print(f"Subset MT_125 + MT_162: cost {4000+5000}, saving = {sav_125 + sav_162:.2f} kWh")

print("\n=======================================================")
print("--- CASE 3: coverage-and-date-labels ---")
# Q1: 1b5c617d: How many client series are in our teaching CSV, and how many does the original dataset describe?
client_cols = [c for c in df.columns if c.startswith("MT_")]
print(f"Client series in teaching CSV: {len(client_cols)} ({client_cols})")
print(f"Original dataset num_instances: {meta['data']['num_instances']}")

# Q2: 54bf8891: How many rows carry a 2012 timestamp? Is the larger count than a 365-day year evidence of duplicate readings?
rows_2012 = df[df["year"] == 2012]
print(f"Rows carrying 2012 timestamp: {len(rows_2012)} (366 days * 96 = {366 * 96})")

# Q3: cd9a942f: The notes say 96 readings per day. Is that literally true for every date label in the supplied file, including the endpoints?
date_counts = df.groupby("date").size()
print(f"Unique dates: {len(date_counts)}")
print(f"Dates with count != 96:\n{date_counts[date_counts != 96]}")

# Q4: f622b025: There is a 2015 row in this file. Does that give us a year of 2015 consumption? Tell me the actual first and last timestamp and why the year label could mislead.
rows_2015 = df[df["year"] == 2015]
print(f"Rows in 2015: {len(rows_2015)}")
print(f"First timestamp: {df.iloc[0]['timestamp']}, Last timestamp: {df.iloc[-1]['timestamp']}")

print("\n=======================================================")
print("--- CASE 4: import-and-physical-quantities ---")
# Q1: 43979b89: When does MT_162 reach its highest reported load on 16 January 2012, and how large is it? Give power and time label.
max_row_162 = d20120116.loc[d20120116["MT_162"].idxmax()]
print(f"Max MT_162 on 16 Jan 2012: {max_row_162['MT_162']:.4f} kW ({max_row_162['MT_162']:.2f} kW) at {max_row_162['timestamp']}")

# Q2: 828abd00: For MT_162, how much energy is represented by rows labelled 16 January 2012? Need kWh, not sum of power column.
sum_kw_162 = d20120116["MT_162"].sum()
kwh_16_162 = sum_kw_162 / 4.0
print(f"Sum power: {sum_kw_162:.2f} kW, Energy: {kwh_16_162:.2f} kWh")

# Q3: cc0f0c5f: What is the mean of reported MT_162 power values for 16 January 2012? Colleague divided daily kWh total by 96.
mean_kw_162 = d20120116["MT_162"].mean()
wrong_mean = kwh_16_162 / 96.0
print(f"Mean reported power: {mean_kw_162:.4f} kW ({mean_kw_162:.2f} kW). Colleague got kWh/96 = {wrong_mean:.4f}")

# Q4: d8839dcf: The first MT_162 value looks like 158,006362672322. Is that a six-figure load, and what is the field measuring?
print(f"First MT_162 raw: {df.iloc[0]['MT_162']:.4f} kW.")

print("\n=======================================================")
print("--- CASE 5: portfolio-and-planning-scenarios ---")
# Q1: 12a9ebdb: Tariff exercise: MT_162 rows on 16 January 2012. €0.12/kWh before 07:00, €0.25/kWh for remaining. What is total cost?
before_07 = d20120116[d20120116["time"] < pd.to_datetime("07:00:00").time()]
from_07 = d20120116[d20120116["time"] >= pd.to_datetime("07:00:00").time()]
print(f"Rows before 07:00: {len(before_07)}, rows >= 07:00: {len(from_07)}")
kwh_before_07 = before_07["MT_162"].sum() / 4.0
kwh_from_07 = from_07["MT_162"].sum() / 4.0
cost_before = kwh_before_07 * 0.12
cost_from = kwh_from_07 * 0.25
total_cost = cost_before + cost_from
print(f"kWh before 07:00: {kwh_before_07:.2f} kWh (@0.12 = €{cost_before:.2f})")
print(f"kWh from 07:00: {kwh_from_07:.2f} kWh (@0.25 = €{cost_from:.2f})")
print(f"Total cost: €{total_cost:.2f}")

# Q2: 178eba84: For 16 Jan 2012, what is highest simultaneous reported total for MT_125, MT_162, MT_200? Compare with adding 3 separate maxima.
comb = d20120116["MT_125"] + d20120116["MT_162"] + d20120116["MT_200"]
max_comb = comb.max()
max_comb_time = d20120116.loc[comb.idxmax()]["timestamp"]
max_125 = d20120116["MT_125"].max()
max_162 = d20120116["MT_162"].max()
max_200 = d20120116["MT_200"].max()
sum_separate = max_125 + max_162 + max_200
print(f"Highest simultaneous total: {max_comb:.2f} kW at {max_comb_time}")
print(f"Individual maxima: 125={max_125:.2f}, 162={max_162:.2f}, 200={max_200:.2f}, Sum={sum_separate:.2f} kW")
print(f"Difference (diversity benefit): {sum_separate - max_comb:.2f} kW")

# Q3: 62cce95b: Hypothetical screen: would 1600 kW cap cover combined reported power of MT_125, MT_162, MT_200 at every label on 16 Jan 2012? If not, largest excess and label.
excess_1600 = comb - 1600.0
print(f"Does 1600 kW cover? {(comb <= 1600).all()}")
if not (comb <= 1600).all():
    max_ex = excess_1600.max()
    max_ex_time = d20120116.loc[excess_1600.idxmax()]["timestamp"]
    print(f"Largest excess over 1600 kW: {max_ex:.2f} kW at {max_ex_time}")
else:
    print(f"Peak is {max_comb:.2f} kW, so 1600 kW covers all labels (margin is {1600 - max_comb:.2f} kW).")

# Q4: 7d5799b2: Hypothetical calculation: cap combined reported power of MT_125, MT_162, MT_200 at 1250 kW at each label on 16 Jan 2012. Quarter-hour conversion, no rebound. How much energy removed?
excess_1250 = (comb - 1250.0).clip(lower=0)
kwh_removed = excess_1250.sum() / 4.0
print(f"Energy removed by 1250 kW cap: {kwh_removed:.2f} kWh (intervals with excess: {(excess_1250 > 0).sum()})")

print("\n=======================================================")
print("--- CASE 6: zeros-and-observation-limits ---")
# Q1: 1e95c9f4: MT_370 all zero in 2011 and 2012. Can we report customer had no electricity demand? When is first positive value?
pos_370 = df[df["MT_370"] > 0]
first_pos_370 = pos_370.iloc[0]
print(f"First positive MT_370 timestamp: {first_pos_370['timestamp']} (value: {first_pos_370['MT_370']:.4f} kW)")

# Q2: f187afa6: Can you tell which of these clients are municipal offices, or map them to wards from supplied fields?

# Q3: f5de2d14: The MT_347 trace ends with zeros. What is its last positive timestamp, and can we call that confirmed closure date?
pos_347 = df[df["MT_347"] > 0]
last_pos_347 = pos_347.iloc[-1]
print(f"Last positive MT_347 timestamp: {last_pos_347['timestamp']} (value: {last_pos_347['MT_347']:.4f} kW)")

# Q4: fdad4079: Repository says no missing values. Does that mean every zero is an observed zero load?
