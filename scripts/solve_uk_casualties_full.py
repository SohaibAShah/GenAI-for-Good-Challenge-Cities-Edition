import pandas as pd
import numpy as np

print("Loading data...")
col_df = pd.read_csv("sources/SRC_e2c1af58e0f2__dft-road-casualty-statistics-collision-2025.csv", low_memory=False)
cas_df = pd.read_csv("sources/SRC_65a39d9d2386__dft-road-casualty-statistics-casualty-2025.csv", low_memory=False)
veh_df = pd.read_csv("sources/SRC_a1c476447c98__dft-road-casualty-statistics-vehicle-2025.csv", low_memory=False)

# =========================================================================
# Case 2: c243b433-5043-4e91-849e-276bd89b4a12 (West Midlands child-casualty)
# =========================================================================
print("\n" + "="*50 + "\nCASE: c243b433-5043-4e91-849e-276bd89b4a12\n" + "="*50)

# Merge collision info (day_of_week, time, police_force) onto casualties
cas_merged = cas_df.merge(col_df[['collision_index', 'police_force', 'day_of_week', 'time']], on='collision_index', how='left')

# West Midlands: police_force == 20
wm_cas = cas_merged[cas_merged['police_force'] == 20].copy()
u16_all = wm_cas[(wm_cas['age_of_casualty'] >= 0) & (wm_cas['age_of_casualty'] <= 15)]

# Monday-Friday: day_of_week in [2, 3, 4, 5, 6] (since 1=Sunday, 7=Saturday)
# Time windows: 08:00 inclusive to 09:00 exclusive OR 15:00 inclusive to 16:00 exclusive
wm_cas['time_str'] = wm_cas['time'].astype(str)
in_time = ((wm_cas['time_str'] >= '08:00') & (wm_cas['time_str'] < '09:00')) | ((wm_cas['time_str'] >= '15:00') & (wm_cas['time_str'] < '16:00'))
in_weekday = wm_cas['day_of_week'].isin([2, 3, 4, 5, 6])
is_u16 = (wm_cas['age_of_casualty'] >= 0) & (wm_cas['age_of_casualty'] <= 15)

wm_window_cas = wm_cas[in_time & in_weekday & is_u16]
wm_window_cols = wm_window_cas['collision_index'].nunique()
print(f"Q3: Under-16 weekday window casualties: {len(wm_window_cas)}, separate collisions: {wm_window_cols}")

# Q4: Of that group, how many pedestrians and what share?
# casualty_class == 3 is pedestrian (or casualty_type == 0)
n_ped = (wm_window_cas['casualty_class'] == 3).sum()
pct_ped = (n_ped / len(wm_window_cas)) * 100.0
print(f"Q4: Pedestrian casualties: {n_ped} / {len(wm_window_cas)} ({pct_ped:.2f}%)")

# =========================================================================
# Case 3: c293078e-3419-418d-b7d6-0571795bbeac (Severity reporting TV and Hants)
# =========================================================================
print("\n" + "="*50 + "\nCASE: c293078e-3419-418d-b7d6-0571795bbeac\n" + "="*50)

# Police forces: 43 = Thames Valley, 44 = Hampshire
# In casualty table: casualty_severity: 1=Fatal, 2=Serious, 3=Slight
# Sum non-fatal casualty serious-adjustment probabilities: casualty_adjusted_severity_serious
for pf_code, pf_name in [(43, "Thames Valley"), (44, "Hampshire")]:
    cas_pf = cas_merged[cas_merged['police_force'] == pf_code].copy()
    rec_fatal = (cas_pf['casualty_severity'] == 1).sum()
    rec_serious = (cas_pf['casualty_severity'] == 2).sum()
    rec_slight = (cas_pf['casualty_severity'] == 3).sum()
    
    # Non-fatal serious adjustment sum
    non_fatal = cas_pf[cas_pf['casualty_severity'].isin([2, 3])]
    adj_serious = non_fatal['casualty_adjusted_severity_serious'].sum()
    diff = adj_serious - rec_serious
    adj_serious_plus_fatal = adj_serious + rec_fatal
    
    # Injury based reporting share
    # Let's check if there is an IBRS / injury_based column
    ibrs_cols = [c for c in cas_pf.columns if 'injury' in c.lower() or 'ibrs' in c.lower() or 'enhanced' in c.lower()]
    print(f"\n--- {pf_name} (pf={pf_code}) ---")
    print(f"Total casualties: {len(cas_pf)}")
    print(f"Recorded: Fatal={rec_fatal}, Serious={rec_serious}, Slight={rec_slight}")
    print(f"Adjusted Serious: {adj_serious:.2f}, Difference: {diff:.2f}")
    print(f"Adjusted Serious + Recorded Fatal: {adj_serious_plus_fatal:.2f}")
    print(f"IBRS/enhanced columns: {ibrs_cols}")
    if 'enhanced_casualty_severity' in cas_pf.columns:
        print("enhanced_casualty_severity counts:\n", cas_pf['enhanced_casualty_severity'].value_counts(dropna=False))

# =========================================================================
# Case 4: dcb5c59d-1a6f-4c58-a027-d4bb9ad1866b (Micromobility and linked records)
# =========================================================================
print("\n" + "="*50 + "\nCASE: dcb5c59d-1a6f-4c58-a027-d4bb9ad1866b\n" + "="*50)

# Q1: Collision 2025010606376, vehicle 1, casualty 1
c_idx = '2025010606376'
q1_cas = cas_df[(cas_df['collision_index'] == c_idx) & (cas_df['casualty_reference'] == 1)]
q1_veh = veh_df[(veh_df['collision_index'] == c_idx) & (veh_df['vehicle_reference'] == 1)]
print(f"Q1: Collision {c_idx}:")
print("Casualty row:\n", q1_cas[['casualty_reference', 'vehicle_reference', 'casualty_class', 'casualty_type', 'age_of_casualty']])
print("Vehicle row:\n", q1_veh[['vehicle_reference', 'vehicle_type', 'age_of_driver']])

# Q2: Met Police casualty records explicitly e-scooter-flagged
# escooter_flag: let's check values
met_col_idx = set(col_df[col_df['police_force'] == 1]['collision_index'])
met_cas = cas_df[cas_df['collision_index'].isin(met_col_idx)]
met_veh = veh_df[veh_df['collision_index'].isin(met_col_idx)]

print("\nescooter_flag values in met_cas:\n", met_cas['escooter_flag'].value_counts(dropna=False))
print("escooter_flag values in met_veh:\n", met_veh['escooter_flag'].value_counts(dropna=False))

met_cas_escooter = met_cas[met_cas['escooter_flag'] == 1]
print(f"Q2: Met casualty e-scooter flagged: {len(met_cas_escooter)} across {met_cas_escooter['collision_index'].nunique()} collisions")

met_veh_escooter = met_veh[met_veh['escooter_flag'] == 1]
print(f"Q3: Met vehicle e-scooter flagged: {len(met_veh_escooter)} across {met_veh_escooter['collision_index'].nunique()} collisions")

# Q4: casualty_type == 23 across all GB
cas_type_23 = cas_df[cas_df['casualty_type'] == 23]
print(f"Q4: All GB casualties with casualty_type == 23: {len(cas_type_23)}")

# =========================================================================
# Case 5: eadef066-c48c-4d3a-896a-63cb232678be (Met Police bus and coach)
# =========================================================================
print("\n" + "="*50 + "\nCASE: eadef066-c48c-4d3a-896a-63cb232678be\n" + "="*50)

# Bus or coach vehicle types: 10 = Minibus, 11 = Bus or coach (17 or more seats)
# Let's check vehicle_type values in met_veh
bus_vehs = met_veh[met_veh['vehicle_type'].isin([10, 11])]
bus_col_ids = set(bus_vehs['collision_index'])
print(f"Q4 (Met Bus/coach): Bus/coach vehicle records: {len(bus_vehs)}, Collisions involving bus/coach: {len(bus_col_ids)}")
# Check type 11 only as well
bus_vehs_11 = met_veh[met_veh['vehicle_type'] == 11]
print(f"  (Type 11 only: {len(bus_vehs_11)} vehicles, {bus_vehs_11['collision_index'].nunique()} collisions)")

# Q2: Pedestrian casualties (casualty_class == 3)
# Count 1: In a collision involving a bus/coach
cas_in_bus_col = met_cas[met_cas['collision_index'].isin(bus_col_ids)]
ped_in_bus_col = (cas_in_bus_col['casualty_class'] == 3).sum()

# Count 2: Casualties directly linked to the bus vehicle record itself (collision_index + vehicle_reference)
bus_veh_keys = set(zip(bus_vehs['collision_index'], bus_vehs['vehicle_reference']))
met_cas_pairs = list(zip(met_cas['collision_index'], met_cas['vehicle_reference']))
cas_linked_to_bus = met_cas[[p in bus_veh_keys for p in met_cas_pairs]]
ped_linked_to_bus = (cas_linked_to_bus['casualty_class'] == 3).sum()
print(f"Q2: Pedestrians in collisions involving bus/coach: {ped_in_bus_col}, Linked to bus vehicle record: {ped_linked_to_bus}, Difference: {ped_in_bus_col - ped_linked_to_bus}")

# Q3: Among casualties associated with Met Police bus/coach vehicle records:
# How many were passengers? (casualty_class == 2)
passengers_linked = (cas_linked_to_bus['casualty_class'] == 2).sum()
pct_passengers = (passengers_linked / len(cas_linked_to_bus)) * 100.0
print(f"Q3: Total casualties linked to bus/coach vehicle records: {len(cas_linked_to_bus)}")
print(f"    Passengers: {passengers_linked} ({pct_passengers:.2f}%)")
