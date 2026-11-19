import pandas as pd
import networkx as nx

pathways = pd.read_csv("sources/SRC_4777e72e4288__pathways.txt")
stops = pd.read_csv("sources/SRC_9d999a4195e2__stops.txt", low_memory=False)

print("="*50 + "\nCASE: flagstaff-constrained-access\n" + "="*50)

# Flagstaff nodes
fgs_stops = stops[stops['stop_id'].astype(str).str.contains('FGS|10920', case=False, na=False) | stops['stop_name'].str.contains('Flagstaff', case=False, na=False)]
print("Flagstaff stops:\n", fgs_stops[['stop_id', 'stop_name', 'location_type', 'wheelchair_boarding']])

# Build graph
# Unrestricted graph: all modes
G_unrestricted = nx.DiGraph()
for idx, r in pathways.iterrows():
    u, v, t = str(r['from_stop_id']), str(r['to_stop_id']), float(r['traversal_time'])
    G_unrestricted.add_edge(u, v, weight=t, pathway_id=r['pathway_id'], mode=r['pathway_mode'])
    if r['is_bidirectional'] == 1:
        G_unrestricted.add_edge(v, u, weight=t, pathway_id=r['pathway_id'], mode=r['pathway_mode'])

# Step-free graph: modes 1, 5, 6, 7
G_step_free = nx.DiGraph()
for idx, r in pathways[pathways['pathway_mode'].isin([1, 5, 6, 7])].iterrows():
    u, v, t = str(r['from_stop_id']), str(r['to_stop_id']), float(r['traversal_time'])
    G_step_free.add_edge(u, v, weight=t, pathway_id=r['pathway_id'], mode=r['pathway_mode'])
    if r['is_bidirectional'] == 1:
        G_step_free.add_edge(v, u, weight=t, pathway_id=r['pathway_id'], mode=r['pathway_mode'])

# Step-free NO LIFTS: modes 1, 6, 7
G_no_lifts = nx.DiGraph()
for idx, r in pathways[pathways['pathway_mode'].isin([1, 6, 7])].iterrows():
    u, v, t = str(r['from_stop_id']), str(r['to_stop_id']), float(r['traversal_time'])
    G_no_lifts.add_edge(u, v, weight=t, pathway_id=r['pathway_id'], mode=r['pathway_mode'])
    if r['is_bidirectional'] == 1:
        G_no_lifts.add_edge(v, u, weight=t, pathway_id=r['pathway_id'], mode=r['pathway_mode'])

en1 = 'vic:rail:FGS_EN1' # Williams St entrance
en2 = 'vic:rail:FGS_EN2' # La Trobe St entrance
lii = 'vic:rail:FGS_LII' # Williams St lift entrance?
plat1 = '10920'

print("\n--- Q4: Williams St (FGS_EN1) to Platform 1 (10920) ---")
try:
    len_unr = nx.dijkstra_path_length(G_unrestricted, en1, plat1)
    path_unr = nx.dijkstra_path(G_unrestricted, en1, plat1)
    print(f"Unrestricted time: {len_unr} s, path: {path_unr}")
except Exception as e:
    print(f"Unrestricted error: {e}")

try:
    len_sf = nx.dijkstra_path_length(G_step_free, en1, plat1)
    path_sf = nx.dijkstra_path(G_step_free, en1, plat1)
    print(f"Step-free time: {len_sf} s, path: {path_sf}")
    for i in range(len(path_sf)-1):
        u, v = path_sf[i], path_sf[i+1]
        data = G_step_free[u][v]
        print(f"  {u} -> {v}: weight={data['weight']}, mode={data['mode']}, id={data['pathway_id']}")
except Exception as e:
    print(f"Step-free error: {e}")

print("\n--- Q1: La Trobe St (FGS_EN2) to Platform 1 (10920) step-free ---")
try:
    len_en2_sf = nx.dijkstra_path_length(G_step_free, en2, plat1)
    print(f"Step-free from EN2: {len_en2_sf} s")
except nx.NetworkXNoPath:
    print("No step-free path exists from La Trobe St (FGS_EN2) to Platform 1!")
except Exception as e:
    print(f"EN2 error: {e}")

print("\n--- Q2: Step-free NO LIFTS from EN1 to Platform 1 ---")
try:
    len_no_lifts = nx.dijkstra_path_length(G_no_lifts, en1, plat1)
    print(f"No lifts time: {len_no_lifts} s")
except nx.NetworkXNoPath:
    print("No path exists without lifts! Route is disconnected / broken.")
except Exception as e:
    print(f"No lifts error: {e}")

print("\n--- Q3: Departure 08:57:30, step-free time + 30s buffer ---")
if 'len_sf' in locals():
    tot_budget = len_sf + 30.0
    # latest start
    from datetime import datetime, timedelta
    dep_time = datetime(2026, 11, 4, 8, 57, 30)
    start_time = dep_time - timedelta(seconds=tot_budget)
    print(f"Total time budget: {tot_budget} seconds ({tot_budget/60:.1f} min)")
    print(f"Latest start at Williams St entrance: {start_time.strftime('%H:%M:%S')}")
