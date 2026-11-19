import pandas as pd

# Test encodings
for enc in ['latin1', 'iso-8859-1', 'cp1252', 'utf-8']:
    try:
        df = pd.read_csv("sources/SRC_18ad7d6486a3__outremont.csv", encoding=enc)
        print(f"Decoded successfully with {enc}: {len(df)} rows, cols: {df.columns.tolist()[:8]}")
        break
    except Exception as e:
        print(f"Failed with {enc}: {e}")

# Q1 (already solved): 0 blank DHP, but does every row have positive?
# In outremont, some DHP are 0 or <= 0
if 'DHP' in df.columns:
    dhp_num = pd.to_numeric(df['DHP'].astype(str).str.replace(',', '.'), errors='coerce')
    print("DHP non-positive count:", (dhp_num <= 0).sum())
    print("First DHP value:", df['DHP'].iloc[0])

# Q2: INV_TYPE value counts
if 'INV_TYPE' in df.columns:
    print("\nINV_TYPE value counts:\n", df['INV_TYPE'].value_counts(dropna=False))

# Q3: Coord_X/Coord_Y vs Latitude/Longitude
lat_lon_complete = (df['Latitude'].notna() & (df['Latitude'] != 0) & df['Longitude'].notna() & (df['Longitude'] != 0)).sum()
# Check raw nulls too
print(f"Latitude nulls: {df['Latitude'].isna().sum()}, Longitude nulls: {df['Longitude'].isna().sum()}")
xy_complete = (df['Coord_X'].notna() & df['Coord_Y'].notna()).sum()
print(f"Coord_X nulls: {df['Coord_X'].isna().sum()}, Coord_Y nulls: {df['Coord_Y'].isna().sum()}")
print(f"Complete Lat/Lon pairs: {lat_lon_complete}, Complete Coord_X/Coord_Y pairs: {xy_complete}")
print("Coord_X/Y sample:\n", df[['Coord_X', 'Coord_Y', 'Latitude', 'Longitude']].head(5))
