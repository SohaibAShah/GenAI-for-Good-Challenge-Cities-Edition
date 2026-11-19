import json
import geopandas as gpd

reg = gpd.read_file('sources/SRC_6d18ee871a91__register.geojson')
inv = gpd.read_file('sources/SRC_2af3e1e5670c__inventory.geojson')

print(f"Register features: {len(reg)}")
print(f"Inventory features: {len(inv)}")

with open('sources/SRC_9695810b87c3__inventory-metadata.json') as f:
    inv_meta = json.load(f)
with open('sources/SRC_a906ac21f742__register-metadata.json') as f:
    reg_meta = json.load(f)

print("Inv meta description/notes:", inv_meta['result'].get('notes', ''))
print("Reg meta description/notes:", reg_meta['result'].get('notes', ''))
