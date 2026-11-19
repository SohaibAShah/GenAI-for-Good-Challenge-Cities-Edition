import geopandas as gpd

reg = gpd.read_file('sources/SRC_6d18ee871a91__register.geojson')
for col in reg.columns:
    s = reg[col].astype(str)
    matches = s[s.str.contains('ausserhalb', case=False)]
    if len(matches) > 0:
        print(f"Col {col}: {len(matches)} matches, sample: {matches.unique()[:5]}")
    matches2 = s[s.str.contains('stadtgebiet', case=False)]
    if len(matches2) > 0:
        print(f"Col {col} stadtgebiet: {len(matches2)} matches, sample: {matches2.unique()[:5]}")
