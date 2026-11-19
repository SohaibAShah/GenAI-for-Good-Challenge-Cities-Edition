import pandas as pd
import numpy as np

day = pd.read_csv('sources/SRC_7824dbf4af25__day.csv')
hour = pd.read_csv('sources/SRC_9653e8986c3b__hour.csv')

print(f"day.csv shape: {day.shape}")
print("day columns:", day.columns.tolist())
print(f"hour.csv shape: {hour.shape}")
print("hour columns:", hour.columns.tolist())

# =========================================================================
# Case 1: coverage-and-keys
# =========================================================================
print("\n" + "="*50 + "\nCASE: coverage-and-keys\n" + "="*50)

# Q1: [1677ccc8-6951-44b7-8b13-0139d3ceea54]
# What period have we actually been given, and how do the yr codes map to calendar years? Please include the number of daily records.
print("--- Q1 ---")
min_date = day['dteday'].min()
max_date = day['dteday'].max()
total_daily = len(day)
yr_map = day.groupby('yr')['dteday'].agg(['min', 'max', 'count'])
print(f"Period: {min_date} to {max_date}")
print(f"Total daily records: {total_daily}")
print(f"yr mapping:\n{yr_map}")

# Q2: [30fe1345-21de-4df6-aa0b-1e739ec1e7db]
# It says there are no missing values. Does that also mean every date has all 24 hour labels? Count the absent date–hour pairs and affected dates, and check for blank hourly cells.
print("--- Q2 ---")
# Check missing cells in hour.csv
blank_cells = hour.isna().sum().sum()
print(f"Blank hourly cells: {blank_cells}")
# Count date-hour pairs
dates = day['dteday'].unique()
expected_pairs = len(dates) * 24
actual_pairs = len(hour)
absent_pairs = expected_pairs - actual_pairs
# affected dates
hours_per_date = hour.groupby('dteday')['hr'].count()
affected_dates = (hours_per_date < 24).sum()
print(f"Expected pairs: {expected_pairs}, Actual: {actual_pairs}, Absent pairs: {absent_pairs}")
print(f"Affected dates with <24 hours: {affected_dates}")

# Q3: [629669a8-0e9e-4f32-a081-3751a4c9eae7]
# The catalogue says 17,389 hourly records. How many are actually in our hour.csv, and how far apart are those counts?
print("--- Q3 ---")
actual_hourly = len(hour)
catalog_count = 17389
diff_hourly = catalog_count - actual_hourly
print(f"Catalogue count: {catalog_count}, actual hour.csv: {actual_hourly}, difference: {diff_hourly}")

# Q4: [befcb93c-26b2-4cb2-8604-9507f2a926ec]
# Can I join the daily and hourly tables on instant? For example, what does instant 2 refer to in each file?
print("--- Q4 ---")
row_day_2 = day[day['instant'] == 2].iloc[0]
row_hr_2 = hour[hour['instant'] == 2].iloc[0]
print(f"Day instant 2: date={row_day_2['dteday']}, cnt={row_day_2['cnt']}")
print(f"Hour instant 2: date={row_hr_2['dteday']}, hr={row_hr_2['hr']}, cnt={row_hr_2['cnt']}")

# =========================================================================
# Case 2: documentation-and-weather
# =========================================================================
print("\n" + "="*50 + "\nCASE: documentation-and-weather\n" + "="*50)

# Q1: [50e252e0-68ac-4ac1-a4c6-7b3863e53fde]
# For the first hourly record, the old Readme and current publisher metadata would give me different Celsius temperatures. Work out temp under each stated convention and make the disagreement explicit.
print("--- Q1 ---")
first_hr = hour.iloc[0]
norm_t = first_hr['temp']
print(f"First hourly temp (normalized): {norm_t}")
# In UCI Bike Sharing:
# Readme formula: t_real = temp * (47 - (-8)) + (-8) = temp * 55 - 8 OR temp * 41 (if normalized by 41)
# Let's check both formulas
t_celsius_1 = norm_t * (39 - (-8)) + (-8) # t_min = -8, t_max = +39
t_celsius_2 = norm_t * 41 # normalized by dividing by 41 (max temp 41)
print(f"Formula 1 (temp * 41): {norm_t * 41:.2f} C")
print(f"Formula 2 (t_min=-8, t_max=+39: temp*47 - 8): {norm_t * (39 - (-8)) - 8:.2f} C")

# Q2: [76e8dde8-8a64-45b2-aa67-27a887be01d0]
# The first hourly row has hum=0.81. What relative humidity percentage should the dashboard show?
print("--- Q2 ---")
print(f"First row hum: {first_hr['hum']} -> {first_hr['hum'] * 100:.0f}%")

# Q4: [d28c224c-5098-4b3d-9107-6f960522aa9e]
# For the last hourly row, undo the documented windspeed division by 67. What value do you get? Do these supplied documents establish that its physical unit is metres per second?
print("--- Q4 ---")
last_hr = hour.iloc[-1]
norm_w = last_hr['windspeed']
raw_w = norm_w * 67
print(f"Last hourly windspeed normalized: {norm_w}, multiplied by 67: {raw_w:.4f} (or {round(raw_w)})")

# =========================================================================
# Case 3: incomplete-hours-and-denominators
# =========================================================================
print("\n" + "="*50 + "\nCASE: incomplete-hours-and-denominators\n" + "="*50)

# Q1: [0e000229-2b6a-467a-9c84-5f79b7c5a2ce]
# Did the hourly export drop leap day altogether? Check 29 February 2012 and tell me how many hourly rows it has and which hour label is absent.
print("--- Q1 ---")
leap_hrs = hour[hour['dteday'] == '2012-02-29']
present_hrs = sorted(leap_hrs['hr'].tolist())
absent_hr = [h for h in range(24) if h not in present_hrs]
print(f"2012-02-29 hourly rows: {len(leap_hrs)}, absent hour: {absent_hr}")

# Q2: [35422437-71cd-43c8-a266-e8395c04828e]
# What hourly coverage do we have for 30 October 2012: how many rows, and the first and last hour labels? Please do not fill in unrecorded hours.
print("--- Q2 ---")
sandy_hrs = hour[hour['dteday'] == '2012-10-30']
print(f"2012-10-30 hourly rows: {len(sandy_hrs)}, first hr: {sandy_hrs['hr'].min()}, last hr: {sandy_hrs['hr'].max()}")

# Q3: [7ed885b2-f4f4-43b6-a461-9d6b6dfa71d7]
# Which supplied date has the lowest daily cnt? Give its rentals and hourly row count. Can I read the missing hourly rows as proof that the service was closed for the rest of that day?
print("--- Q3 ---")
lowest_day = day.loc[day['cnt'].idxmin()]
lowest_date = lowest_day['dteday']
lowest_cnt = lowest_day['cnt']
lowest_hr_rows = len(hour[hour['dteday'] == lowest_date])
print(f"Lowest cnt date: {lowest_date}, cnt={lowest_cnt}, hourly rows={lowest_hr_rows}")

# Q4: [a34b2f74-b1d5-49a2-8bfc-ede125cbc45f]
# For 2 January 2011, which hour label is absent? Compare the mean normalised temp over recorded hours with a mean that inserts zero for the absent hour and divides by 24. Give both to six decimals; which matches the daily temp to that precision?
print("--- Q4 ---")
jan2_hrs = hour[hour['dteday'] == '2011-01-02']
jan2_absent = [h for h in range(24) if h not in jan2_hrs['hr'].tolist()]
mean_recorded = jan2_hrs['temp'].mean()
mean_div24 = jan2_hrs['temp'].sum() / 24.0
daily_temp = day[day['dteday'] == '2011-01-02']['temp'].iloc[0]
print(f"2011-01-02 absent hour: {jan2_absent}")
print(f"Mean over recorded ({len(jan2_hrs)} hrs): {mean_recorded:.6f}")
print(f"Mean inserting 0 / 24: {mean_div24:.6f}")
print(f"Daily temp in day.csv: {daily_temp:.6f}")

# =========================================================================
# Case 4: planning-and-evidence-limits
# =========================================================================
print("\n" + "="*50 + "\nCASE: planning-and-evidence-limits\n" + "="*50)

# Q1: [25f916dc-8087-4e0f-b415-f3402b9d4598]
# Does weather category 4 mean there were no rentals? Check all recorded hourly examples, give their number and mean cnt, and keep the limits of that evidence clear.
print("--- Q1 ---")
weath4 = hour[hour['weathersit'] == 4]
print(f"Weather 4 count: {len(weath4)}, mean cnt: {weath4['cnt'].mean():.2f}")
print(weath4[['dteday', 'hr', 'cnt']])

# Q3: [3bd94b72-0c92-4770-b2c9-0854e6c1a928]
# Try a hypothetical support budget for 29–30 October 2012: 0.50 credits per casual rental, 0.20 per registered rental, plus 15 credits for each of those dates with at least one recorded rental. What is the total? Count recorded rental events, not distinct customers.
print("--- Q3 ---")
oct_dates = day[day['dteday'].isin(['2012-10-29', '2012-10-30'])]
tot_cas = oct_dates['casual'].sum()
tot_reg = oct_dates['registered'].sum()
dates_with_rentals = len(oct_dates[oct_dates['cnt'] > 0])
budget = tot_cas * 0.50 + tot_reg * 0.20 + dates_with_rentals * 15
print(f"Oct 29-30: casual={tot_cas}, reg={tot_reg}, active dates={dates_with_rentals}, total budget={budget:.2f}")

# Q4: [ee60e635-6d1b-42d6-a56d-d47a507b2bae]
# Which date had the highest recorded daily demand? Give total rentals and the share classed as casual, so we can describe that day without calling rentals unique visitors.
print("--- Q4 ---")
highest_day = day.loc[day['cnt'].idxmax()]
high_date = highest_day['dteday']
high_cnt = highest_day['cnt']
high_cas = highest_day['casual']
cas_share = (high_cas / high_cnt) * 100.0
print(f"Highest demand date: {high_date}, total rentals={high_cnt}, casual={high_cas} ({cas_share:.2f}%)")

# =========================================================================
# Case 5: rental-accounting
# =========================================================================
print("\n" + "="*50 + "\nCASE: rental-accounting\n" + "="*50)

# Q1: [20abdd42-06bf-4526-a214-a71727cffccd]
# How much did recorded annual rentals grow from 2011 to 2012? I need both annual totals and the percentage change using 2011 as the baseline.
print("--- Q1 ---")
tot_2011 = day[day['yr'] == 0]['cnt'].sum()
tot_2012 = day[day['yr'] == 1]['cnt'].sum()
pct_growth = ((tot_2012 - tot_2011) / tot_2011) * 100.0
print(f"2011 total: {tot_2011}, 2012 total: {tot_2012}, growth: {pct_growth:.2f}%")

# Q2: [29d5566f-c795-4b6c-a2d5-2097b25ccbea]
# Before I build the dashboard, can you reconcile daily rental totals with the hourly file? Give the total rentals in each and the number of dates where their daily cnt totals disagree.
print("--- Q2 ---")
sum_day = day['cnt'].sum()
sum_hr = hour['cnt'].sum()
hr_by_date = hour.groupby('dteday')['cnt'].sum().reset_index()
merged_cnt = pd.merge(day[['dteday', 'cnt']], hr_by_date, on='dteday', suffixes=('_day', '_hr'))
disagree = (merged_cnt['cnt_day'] != merged_cnt['cnt_hr']).sum()
print(f"Total day cnt: {sum_day}, Total hr cnt: {sum_hr}, Disagreeing dates: {disagree}")

# Q3: [634441d4-dbab-4d2a-8af7-fddc9ca9966d]
# Does cnt always equal casual plus registered? Check both files rather than just the first few rows.
print("--- Q3 ---")
day_mismatch = (day['cnt'] != (day['casual'] + day['registered'])).sum()
hr_mismatch = (hour['cnt'] != (hour['casual'] + hour['registered'])).sum()
print(f"Day cnt mismatch count: {day_mismatch}, Hour cnt mismatch count: {hr_mismatch}")

# Q4: [8bf7bd6f-9118-4127-ba3c-be4948a914bd]
# Which calendar month in 2012 had the most recorded rentals, and what was its total?
print("--- Q4 ---")
day_2012 = day[day['yr'] == 1]
month_totals = day_2012.groupby('mnth')['cnt'].sum()
top_month = month_totals.idxmax()
top_month_cnt = month_totals.max()
print(f"Top month in 2012: month {top_month} with {top_month_cnt} rentals")

# =========================================================================
# Case 6: workdays-and-demand-profiles
# =========================================================================
print("\n" + "="*50 + "\nCASE: workdays-and-demand-profiles\n" + "="*50)

# Q1: [475a06f0-ccc0-47be-9ef4-7febad339fdb]
# We are planning the support desk rota. Which hour label has the highest mean cnt on working days, and which on other days? Average only recorded hourly rows and give each winning mean.
print("--- Q1 ---")
hr_work = hour[hour['workingday'] == 1].groupby('hr')['cnt'].mean()
hr_nonwork = hour[hour['workingday'] == 0].groupby('hr')['cnt'].mean()
print(f"Working days top hour: hr {hr_work.idxmax()} with mean {hr_work.max():.2f}")
print(f"Non-working days top hour: hr {hr_nonwork.idxmax()} with mean {hr_nonwork.max():.2f}")

# Q2: [4fa4902f-c43a-4276-bbbb-ffa11b703f8d]
# What is the average daily cnt on working days versus other days? Use the supplied workingday flag and one observation per date.
print("--- Q2 ---")
work_mean = day[day['workingday'] == 1]['cnt'].mean()
nonwork_mean = day[day['workingday'] == 0]['cnt'].mean()
print(f"Working day mean daily cnt: {work_mean:.2f}")
print(f"Other days mean daily cnt: {nonwork_mean:.2f}")

# Q3: [77a19e2e-ec71-477e-bee0-8e2794b762e4]
# Christmas Day 2012 was a Tuesday. Does that make it a working day in this dataset? Check the supplied flags and explain.
print("--- Q3 ---")
xmas = day[day['dteday'] == '2012-12-25'].iloc[0]
print(f"2012-12-25: holiday={xmas['holiday']}, workingday={xmas['workingday']}, weekday={xmas['weekday']}")

# Q4: [f35043c9-58dd-4105-88cf-58c7bd546ed5]
# At hour 17 on working days, should the mean use the number of recorded rows or every working date? Give both denominators and both resulting averages, with the second calculation explicitly treating an absent hour as zero.
print("--- Q4 ---")
hr17_work = hour[(hour['workingday'] == 1) & (hour['hr'] == 17)]
n_recorded = len(hr17_work)
tot_work_dates = len(day[day['workingday'] == 1])
sum_cnt_hr17 = hr17_work['cnt'].sum()
mean_rec = sum_cnt_hr17 / n_recorded
mean_all_dates = sum_cnt_hr17 / tot_work_dates
print(f"Hour 17 working days: sum={sum_cnt_hr17}")
print(f"Denominator recorded rows: {n_recorded}, mean: {mean_rec:.2f}")
print(f"Denominator all working dates: {tot_work_dates}, mean: {mean_all_dates:.2f}")
