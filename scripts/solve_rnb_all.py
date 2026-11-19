#!/usr/bin/env python3
import json
import geopandas as gpd
import pandas as pd
from shapely.geometry import shape, Point, Polygon
from pyproj import Transformer

# Load files
with open("sources/SRC_c49f7085fa41__Records.json") as f:
    records = json.load(f)

with open("sources/SRC_73c107c36dd2__BuildingDetails.json") as f:
    details = json.load(f)

gdf = gpd.read_file("sources/SRC_19befa46a111__Buildings.geojson")
gdf_2154 = gdf.to_crs("EPSG:2154")

rec_by_id = {r["rnb_id"]: r for r in records}
det_by_id = {d["rnb_id"]: d for d in details}

print("=== CASE: rnb-joins-and-map-export ===")
# Q1: Flatten addresses and ext_ids for X1MQXNXA5C4P
b_x1 = det_by_id.get("X1MQXNXA5C4P", rec_by_id.get("X1MQXNXA5C4P"))
addr_x1 = b_x1.get("addresses", [])
ext_x1 = b_x1.get("ext_ids", [])
cross_product_x1 = len(addr_x1) * len(ext_x1)
print(f"X1MQXNXA5C4P: {len(addr_x1)} addresses, {len(ext_x1)} ext_ids -> cross product join: {cross_product_x1} rows; represents 1 building")

# Q2: S9A8TZSDNXME marker lon/lat and building outline field
b_s9 = det_by_id.get("S9A8TZSDNXME", rec_by_id.get("S9A8TZSDNXME"))
print(f"S9A8TZSDNXME point: {b_s9.get('point')}")
print(f"Building outline field: 'shape' (or 'geometry' in geojson)")

# Q3: Shortlist footprint area > 500 m2, >= 2 address links, >= 2 parcel links
shortlist = []
for rnb_id, d in det_by_id.items():
    geom_2154 = gdf_2154[gdf_2154["rnb_id"] == rnb_id]["geometry"].iloc[0]
    area = geom_2154.area if geom_2154.geom_type in ["Polygon", "MultiPolygon"] else 0
    n_addr = len(d.get("addresses", []))
    n_plot = len(d.get("plots", []))
    if area > 500 and n_addr >= 2 and n_plot >= 2:
        shortlist.append((rnb_id, area, n_addr, n_plot))
print("Shortlist (area > 500, addr >= 2, plot >= 2):", shortlist)

# Q4: nonblank postal codes and commune INSEE code
postal_codes = set()
insee_codes = set()
for r in records:
    for a in r.get("addresses", []):
        pc = a.get("postal_code") or a.get("postcode")
        ic = a.get("commune_insee_code") or a.get("insee_code")
        if pc and str(pc).strip():
            postal_codes.add(str(pc).strip())
        if ic and str(ic).strip():
            insee_codes.add(str(ic).strip())
print(f"Postal codes: {sorted(list(postal_codes))}, INSEE codes: {sorted(list(insee_codes))}")

print("\n=== CASE: rnb-parcel-evidence ===")
# Q1: Identify owner of S9A8TZSDNXME?
# Answer: No, parcel links represent geometric cadastral intersections, not ownership or fiscal records.

# Q2: S9A8TZSDNXME parcel links, largest share parcel and %
plots_s9 = b_s9.get("plots", [])
print(f"S9A8TZSDNXME plots count: {len(plots_s9)}")
for p in plots_s9:
    print("  plot:", p)

# Q3: CG81TDJ17AXG % on parcel 59350000MP0409? Does that tell % of parcel built on?
b_cg = det_by_id.get("CG81TDJ17AXG", rec_by_id.get("CG81TDJ17AXG"))
plots_cg = b_cg.get("plots", [])
print(f"CG81TDJ17AXG plots count: {len(plots_cg)}")
for p in plots_cg:
    print("  plot:", p)

# Q4: CG81TDJ17AXG sum of ratios and area left outside
cg_geom_2154 = gdf_2154[gdf_2154["rnb_id"] == "CG81TDJ17AXG"]["geometry"].iloc[0]
cg_area = cg_geom_2154.area
sum_ratios = sum(p.get("bdg_cover_ratio", 0) for p in plots_cg)
area_outside = cg_area * (1.0 - sum_ratios)
print(f"CG81TDJ17AXG area: {cg_area:.2f} m2, sum ratios: {sum_ratios * 100:.2f}%, area outside: {area_outside:.2f} m2")

print("\n=== CASE: rnb-address-identity ===")
# Q1: CG81TDJ17AXG BAN vs bdnb and no ban_id
addr_cg = b_cg.get("addresses", [])
from_ban = sum(1 for a in addr_cg if a.get("source", "").lower() == "ban")
from_bdnb = sum(1 for a in addr_cg if a.get("source", "").lower() == "bdnb")
no_ban_id = sum(1 for a in addr_cg if not a.get("ban_id"))
print(f"CG81TDJ17AXG addresses: total={len(addr_cg)}, from BAN={from_ban}, from BDNB={from_bdnb}, no ban_id={no_ban_id}")

# Q2: 281 and 281 BIS Rue du Faubourg des Postes
match_281 = []
for r in records:
    r_id = r["rnb_id"]
    for a in r.get("addresses", []):
        street = str(a.get("street", ""))
        num = str(a.get("street_number", ""))
        rep = str(a.get("street_rep", ""))
        full = f"{num} {rep} {street}".strip().lower()
        if "281" in full and "postes" in full:
            match_281.append((r_id, a.get("id"), full, a))
print("281 Rue du Faubourg des Postes matches:", match_281)

# Q3: Cleanup queues: no address vs missing at least one ban_id
no_addr_bldgs = []
missing_ban_id_bldgs = []
for r in records:
    rid = r["rnb_id"]
    addrs = r.get("addresses", [])
    if len(addrs) == 0:
        no_addr_bldgs.append(rid)
    else:
        if any(not a.get("ban_id") for a in addrs):
            missing_ban_id_bldgs.append(rid)
print(f"Buildings with no address: {len(no_addr_bldgs)}")
print(f"Buildings with address but missing at least one ban_id: {len(missing_ban_id_bldgs)}")

# Q4: 59 Rue de la Drève
match_dreve = []
for r in records:
    rid = r["rnb_id"]
    for a in r.get("addresses", []):
        street = str(a.get("street", "")).lower()
        num = str(a.get("street_number", ""))
        if "59" in num and "drève" in street or "dreve" in street:
            match_dreve.append((rid, a))
print("59 Rue de la Drève matches:", match_dreve)
