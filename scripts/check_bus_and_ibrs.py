import pandas as pd

col_df = pd.read_csv("sources/SRC_e2c1af58e0f2__dft-road-casualty-statistics-collision-2025.csv", low_memory=False)
cas_df = pd.read_csv("sources/SRC_65a39d9d2386__dft-road-casualty-statistics-casualty-2025.csv", low_memory=False)
veh_df = pd.read_csv("sources/SRC_a1c476447c98__dft-road-casualty-statistics-vehicle-2025.csv", low_memory=False)

cas_merged = cas_df.merge(col_df[['collision_index', 'police_force', 'day_of_week', 'time']], on='collision_index', how='left')

# Thames Valley & Hampshire injury-based share
for pf_code, pf_name in [(43, "Thames Valley"), (44, "Hampshire")]:
    cas_pf = cas_merged[cas_merged['police_force'] == pf_code]
    print(f"\n--- {pf_name} casualty_injury_based ---")
    print(cas_pf['casualty_injury_based'].value_counts(dropna=False))
    ibrs_cnt = (cas_pf['casualty_injury_based'] == 1).sum()
    pct_ibrs = (ibrs_cnt / len(cas_pf)) * 100.0
    print(f"IBRS count: {ibrs_cnt} / {len(cas_pf)} ({pct_ibrs:.2f}%)")

# Met Police bus pedestrians check
met_col_idx = set(col_df[col_df['police_force'] == 1]['collision_index'])
met_cas = cas_df[cas_df['collision_index'].isin(met_col_idx)]
met_veh = veh_df[veh_df['collision_index'].isin(met_col_idx)]

# Try vehicle_type == 11 vs [10, 11]
for vtypes, label in [([11], "Type 11 only (Bus or coach)"), ([10, 11], "Types 10 & 11 (Minibus + Bus/coach)")]:
    b_v = met_veh[met_veh['vehicle_type'].isin(vtypes)]
    b_c_idx = set(b_v['collision_index'])
    c_in_col = met_cas[met_cas['collision_index'].isin(b_c_idx)]
    p_in_col = (c_in_col['casualty_class'] == 3).sum()
    
    b_v_keys = set(zip(b_v['collision_index'], b_v['vehicle_reference']))
    m_pairs = list(zip(met_cas['collision_index'], met_cas['vehicle_reference']))
    c_linked = met_cas[[p in b_v_keys for p in m_pairs]]
    p_linked = (c_linked['casualty_class'] == 3).sum()
    print(f"\n{label}:")
    print(f"  Pedestrians in bus collisions: {p_in_col}")
    print(f"  Pedestrians linked to bus vehicle: {p_linked}")
    print(f"  Difference: {p_in_col - p_linked}")

# Collision 2025010606376 casualty details
c_idx = '2025010606376'
q1_cas = cas_df[(cas_df['collision_index'] == c_idx) & (cas_df['casualty_reference'] == 1)].iloc[0]
q1_veh = veh_df[(veh_df['collision_index'] == c_idx) & (veh_df['vehicle_reference'] == 1)].iloc[0]
print(f"\nCollision {c_idx}:")
print(f"Casualty age: {q1_cas['age_of_casualty']}, class: {q1_cas['casualty_class']} (1=Driver, 2=Passenger, 3=Pedestrian)")
print(f"Vehicle driver age: {q1_veh['age_of_driver']}, vehicle_type: {q1_veh['vehicle_type']}")
