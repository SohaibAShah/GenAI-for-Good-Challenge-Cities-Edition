import pandas as pd

manifest = pd.read_csv('SourceManifest.csv')
sids = [
    'SRC_e461db035eba', 'SRC_179f38e05b94', # GTFS Melbourne / Flagstaff
    'SRC_7824dbf4af25', 'SRC_9653e8986c3b', # Bike share
    'SRC_1613187ceffd', 'SRC_f2859e17ab7b', # Bus 01-04 ods
    'SRC_e2c1af58e0f2', 'SRC_65a39d9d2386', 'SRC_a1c476447c98', # Transport
    'SRC_ab3be2a176cc', 'SRC_5195dc68e716', 'SRC_fe5a1ab1b0b3', 'SRC_300616157ffd' # SNCF
]

for sid in sids:
    row = manifest[manifest['Source_ID'] == sid]
    if len(row) > 0:
        print(f"{sid:<18} | {row['Original_File'].values[0]:<35} | {row['File'].values[0]}")
