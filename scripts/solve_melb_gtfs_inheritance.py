import pandas as pd

stops = pd.read_csv("sources/SRC_9d999a4195e2__stops.txt", low_memory=False)

print("="*50 + "\nCASE: inheritance-and-evidence-limits\n" + "="*50)

# Q1: Blackburn Lift 1
b_lift = stops[stops['stop_name'].str.contains('Blackburn Lift 1', case=False, na=False) | stops['stop_id'].str.contains('BBN_LI1', case=False, na=False)]
print("Blackburn Lift 1:\n", b_lift[['stop_id', 'stop_name', 'parent_station', 'wheelchair_boarding']])
if len(b_lift) > 0 and pd.notna(b_lift['parent_station'].iloc[0]):
    parent_id = b_lift['parent_station'].iloc[0]
    parent = stops[stops['stop_id'] == parent_id]
    print("Parent record:\n", parent[['stop_id', 'stop_name', 'location_type', 'wheelchair_boarding']])

# Q2: Heyington station and stops
hey_stops = stops[stops['stop_name'].str.contains('Heyington', case=False, na=False) | stops['stop_id'].str.contains('HEY', case=False, na=False)]
print("\nHeyington records:\n", hey_stops[['stop_id', 'stop_name', 'location_type', 'parent_station', 'wheelchair_boarding']])

# Q3: fare URL in agency
agency = pd.read_csv("sources/SRC_179f38e05b94__agency.txt")
print("\nAgency fare URL:\n", agency.get('agency_fare_url', 'No agency_fare_url column'))
