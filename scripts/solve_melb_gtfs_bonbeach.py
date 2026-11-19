import pandas as pd
import networkx as nx

pathways = pd.read_csv("sources/SRC_4777e72e4288__pathways.txt")
stops = pd.read_csv("sources/SRC_9d999a4195e2__stops.txt", low_memory=False)

print("="*50 + "\nCASE: directed-pathways-and-costs\n" + "="*50)

# Inspect zero traversal_time links
zero_time_links = pathways[pathways['traversal_time'] == 0]
print(f"Total pathways in file: {len(pathways)}")
print(f"Zero traversal_time pathways: {len(zero_time_links)}")

# Inspect Bonbeach station nodes
bon_stops = stops[stops['stop_id'].astype(str).str.contains('BON|11229', case=False, na=False) | stops['stop_name'].str.contains('Bonbeach', case=False, na=False)]
print("Bonbeach stops/nodes:\n", bon_stops[['stop_id', 'stop_name', 'location_type']])

bon_stop_ids = set(bon_stops['stop_id'].astype(str))
bon_pathways = pathways[pathways['from_stop_id'].astype(str).isin(bon_stop_ids) | pathways['to_stop_id'].astype(str).isin(bon_stop_ids)]
print("\nBonbeach pathways:\n", bon_pathways[['pathway_id', 'from_stop_id', 'to_stop_id', 'pathway_mode', 'is_bidirectional', 'traversal_time']])

# Let's inspect the graph
# Step-free model permits modes 1, 5, 6, 7
# Mode 1: walkway, 2: stairs, 3: moving walkway, 4: escalator, 5: lift, 6: fare gate, 7: exit gate
step_free_modes = [1, 5, 6, 7]

# Build directed graph
# For bidirectional (is_bidirectional == 1), add reverse edge with same traversal_time
G_step_free = nx.DiGraph()
for idx, r in pathways[pathways['pathway_mode'].isin(step_free_modes)].iterrows():
    u, v, t = str(r['from_stop_id']), str(r['to_stop_id']), float(r['traversal_time'])
    G_step_free.add_edge(u, v, weight=t, pathway_id=r['pathway_id'], mode=r['pathway_mode'])
    if r['is_bidirectional'] == 1:
        G_step_free.add_edge(v, u, weight=t, pathway_id=r['pathway_id'], mode=r['pathway_mode'])

plat2 = '11229'
ent3 = 'vic:rail:BON_EN3'

# Forward: plat2 -> ent3
try:
    len_fwd = nx.dijkstra_path_length(G_step_free, plat2, ent3)
    path_fwd = nx.dijkstra_path(G_step_free, plat2, ent3)
    print(f"Forward (plat2 -> ent3): {len_fwd} s, path: {path_fwd}")
except Exception as e:
    print(f"Forward error: {e}")

# Return: ent3 -> plat2
try:
    len_ret = nx.dijkstra_path_length(G_step_free, ent3, plat2)
    path_ret = nx.dijkstra_path(G_step_free, ent3, plat2)
    print(f"Return (ent3 -> plat2): {len_ret} s, path: {path_ret}")
    # Inspect each edge on path_ret
    for i in range(len(path_ret)-1):
        u, v = path_ret[i], path_ret[i+1]
        data = G_step_free[u][v]
        print(f"  {u} -> {v}: weight={data['weight']}, mode={data['mode']}, id={data['pathway_id']}")
except Exception as e:
    print(f"Return error: {e}")

# What if ALL pathways were bidirectional?
G_all_bidi = nx.DiGraph()
for idx, r in pathways[pathways['pathway_mode'].isin(step_free_modes)].iterrows():
    u, v, t = str(r['from_stop_id']), str(r['to_stop_id']), float(r['traversal_time'])
    G_all_bidi.add_edge(u, v, weight=t)
    G_all_bidi.add_edge(v, u, weight=t)

try:
    len_ret_bidi = nx.dijkstra_path_length(G_all_bidi, ent3, plat2)
    print(f"Return if all bidirectional: {len_ret_bidi} s")
    print(f"Understatement: {len_ret - len_ret_bidi} s")
except Exception as e:
    print(f"Bidi return error: {e}")
