import geopandas as gpd
import pandas as pd

reg = gpd.read_file('sources/SRC_6d18ee871a91__register.geojson')
inv = gpd.read_file('sources/SRC_2af3e1e5670c__inventory.geojson')

print(f"Register features: {len(reg)}")
print("Register columns:", reg.columns.tolist())
print(f"Inventory features: {len(inv)}")
print("Inventory columns:", inv.columns.tolist())

# Q1: uuid_tlm3d in inventory
print("\n--- Q1: uuid_tlm3d in inventory ---")
tlm_col = [c for c in inv.columns if 'tlm3d' in c.lower()][0]
print(f"TLM col: {tlm_col}")
empty_tlm = inv[tlm_col].isna() | (inv[tlm_col].astype(str).str.strip() == "")
print(f"Empty tlm3d count: {empty_tlm.sum()} / {len(inv)}")

# Q2: ausserhalb Stadtgebiet in register
print("\n--- Q2: ausserhalb Stadtgebiet in register ---")
for col in reg.columns:
    if reg[col].dtype == 'object':
        matches = reg[col].astype(str).str.contains('ausserhalb', case=False, na=False)
        if matches.sum() > 0:
            print(f"Found 'ausserhalb' in col '{col}': {matches.sum()} matches")
            val_counts = reg[col].value_counts()
            print(val_counts)
            excluded = matches.sum()
            remaining = len(reg) - excluded
            print(f"Remaining: {remaining}, Excluded: {excluded}")

# Q3: street-tree count from kategorie and status
print("\n--- Q3: kategorie vs status in register / inventory ---")
for df, name in [(reg, 'register'), (inv, 'inventory')]:
    print(f"Checking {name}:")
    for col in ['kategorie', 'status', 'pflanzort', 'baumnummer']:
        if col in df.columns:
            print(f"  {col} values:")
            print(df[col].value_counts(dropna=False).head(10))

# Q4: planting year in inventory
print("\n--- Q4: planting year in inventory ---")
year_col = [c for c in inv.columns if 'jahr' in c.lower() or 'year' in c.lower() or 'pflanz' in c.lower()][0]
print(f"Year col: {year_col}")
print(inv[year_col].value_counts(dropna=False).head(10))
no_year = inv[year_col].isna() | (inv[year_col].astype(str).str.strip() == "") | (inv[year_col] == 0)
print(f"Entries with no planting year: {no_year.sum()} / {len(inv)}")
