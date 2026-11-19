import pandas as pd
import networkx as nx
from pyproj import Geod

geod = Geod(ellps="WGS84")

stops = pd.read_csv("sources/SRC_9d999a4195e2__stops.txt", low_memory=False)
pathways = pd.read_csv("sources/SRC_4777e72e4288__pathways.txt")

print("="*50 + "\nSOUTHERN CROSS PLATFORM 9\n" + "="*50)

# Target: stop 22188 (Southern Cross Platform 9)
p9 = stops[stops['stop_id'] == '22188'].iloc[0]
lat_p9, lon_p9 = p9['stop_lat'], p9['stop_lon']
parent_sss = p9['parent_station']
print(f"Platform 9: stop_id={p9['stop_id']}, parent_station={parent_sss}, lat={lat_p9}, lon={lon_p9}")

# All entrance/exit records of parent station vic:rail:SSS (location_type == 2)
sss_entrances = stops[(stops['parent_station'] == parent_sss) & (stops['location_type'] == 2)]
print(f"Total entrances for Southern Cross ({parent_sss}): {len(sss_entrances)}")

# Straight-line distance to each entrance
ent_dists = []
for idx, r in sss_entrances.iterrows():
    _, _, d = geod.inv(lon_p9, lat_p9, r['stop_lon'], r['stop_lat'])
    ent_dists.append((r['stop_id'], r['stop_name'], d))

df_dists = pd.DataFrame(ent_dists, columns=['stop_id', 'stop_name', 'dist_m']).sort_values('dist_m')
print("\nStraight-line distances to Platform 9:")
print(df_dists.to_string(index=False))

# Build step-free graph (modes 1, 5, 6, 7)
G_step_free = nx.DiGraph()
for idx, r in pathways[pathways['pathway_mode'].isin([1, 5, 6, 7])].iterrows():
    u, v, t = str(r['from_stop_id']), str(r['to_stop_id']), float(r['traversal_time'])
    G_step_free.add_edge(u, v, weight=t, pathway_id=r['pathway_id'], mode=r['pathway_mode'])
    if r['is_bidirectional'] == 1:
        G_step_free.add_edge(v, u, weight=t, pathway_id=r['pathway_id'], mode=r['pathway_mode'])

# Shortest step-free route from each entrance to stop 22188
ent_times = []
for idx, r in sss_entrances.iterrows():
    ent_id = str(r['stop_id'])
    try:
        t_len = nx.dijkstra_path_length(G_step_free, ent_id, '22188')
        path = nx.dijkstra_path(G_step_free, ent_id, '22188')
        ent_times.append((ent_id, r['stop_name'], t_len, path))
    except nx.NetworkXNoPath:
        ent_times.append((ent_id, r['stop_name'], None, []))
    except Exception as e:
        ent_times.append((ent_id, r['stop_name'], str(e), []))

df_times = pd.DataFrame(ent_times, columns=['stop_id', 'stop_name', 'time_s', 'path']).sort_values('time_s')
print("\nStep-free traversal times to Platform 9:")
print(df_times[['stop_id', 'stop_name', 'time_s']].to_string(index=False))
