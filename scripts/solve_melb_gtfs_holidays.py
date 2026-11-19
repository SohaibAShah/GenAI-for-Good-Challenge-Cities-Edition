import pandas as pd

trips = pd.read_csv("sources/SRC_26d049dc8687__trips.txt", low_memory=False)
calendar = pd.read_csv("sources/SRC_dd4d119167a0__calendar.txt")
calendar_dates = pd.read_csv("sources/SRC_a499bf6a5ce6__calendar_dates.txt")

print("="*50 + "\nCASE: holidays-and-service-calendars\n" + "="*50)

# Q1: active trips on 4 November 2026 prohibiting bicycles (bikes_allowed == 2)
# Nov 4, 2026 is Wednesday
dt_nov4 = 20261104
cal_nov4 = calendar[(calendar['start_date'] <= dt_nov4) & (calendar['end_date'] >= dt_nov4) & (calendar['wednesday'] == 1)]['service_id'].tolist()
exc_nov4 = calendar_dates[calendar_dates['date'] == dt_nov4]
add_nov4 = exc_nov4[exc_nov4['exception_type'] == 1]['service_id'].tolist()
rem_nov4 = exc_nov4[exc_nov4['exception_type'] == 2]['service_id'].tolist()
active_sids_nov4 = set(cal_nov4).union(set(add_nov4)) - set(rem_nov4)
active_trips_nov4 = trips[trips['service_id'].isin(active_sids_nov4)]
no_bikes_nov4 = (active_trips_nov4['bikes_allowed'] == 2).sum()
total_no_bikes = (trips['bikes_allowed'] == 2).sum()
print(f"Q1: Active trips on 4 Nov prohibiting bikes (bikes_allowed==2): {no_bikes_nov4} (total in table: {total_no_bikes})")

# Q2: Boxing Day 2026 (December 26, 2026 -> Saturday)
dt_box = 20261226
cal_box = calendar[(calendar['start_date'] <= dt_box) & (calendar['end_date'] >= dt_box) & (calendar['saturday'] == 1)]['service_id'].tolist()
exc_box = calendar_dates[calendar_dates['date'] == dt_box]
add_box = exc_box[exc_box['exception_type'] == 1]['service_id'].tolist()
rem_box = exc_box[exc_box['exception_type'] == 2]['service_id'].tolist()
active_sids_box = set(cal_box).union(set(add_box)) - set(rem_box)
trips_box_active = trips[trips['service_id'].isin(active_sids_box)]
trips_box_ignoring_exc = trips[trips['service_id'].isin(cal_box)]
print(f"Q2: Boxing Day (2026-12-26, Sat): Active after exceptions: {len(trips_box_active)}, Ignoring exceptions: {len(trips_box_ignoring_exc)}")

# Q3: latest end date in calendar.txt
max_end_date = calendar['end_date'].max()
print(f"Q3: Latest end date in calendar.txt: {max_end_date}")

# Q4: 28 December 2026 (Monday, public holiday for Boxing Day / Christmas)
dt_dec28 = 20261228
cal_dec28 = calendar[(calendar['start_date'] <= dt_dec28) & (calendar['end_date'] >= dt_dec28) & (calendar['monday'] == 1)]['service_id'].tolist()
exc_dec28 = calendar_dates[calendar_dates['date'] == dt_dec28]
print("28 Dec exceptions:\n", exc_dec28)
add_dec28 = exc_dec28[exc_dec28['exception_type'] == 1]['service_id'].tolist()
rem_dec28 = exc_dec28[exc_dec28['exception_type'] == 2]['service_id'].tolist()
active_sids_dec28 = set(cal_dec28).union(set(add_dec28)) - set(rem_dec28)
print("Remaining active service IDs on 28 Dec:", active_sids_dec28)
for sid in active_sids_dec28:
    n_t = (trips['service_id'] == sid).sum()
    print(f" Service {sid}: {n_t} trips")
active_trips_dec28 = trips[trips['service_id'].isin(active_sids_dec28)]
print(f"Q4: Total trips on 28 Dec: {len(active_trips_dec28)}")
