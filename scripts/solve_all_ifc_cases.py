import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element
import openpyxl
import pandas as pd
import numpy as np
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union
import re

print("Opening IFC model...")
f = ifcopenshell.open("sources/SRC_9d189c949620__1807_EP_AR_v18.ifc")

# Storey mapping
storeys = {s.Name: s for s in f.by_type("IfcBuildingStorey")}
print("Storeys found:", list(storeys.keys()))

# Get all spaces
all_spaces = f.by_type("IfcSpace")
print(f"Total IfcSpace entities: {len(all_spaces)}")

# Function to get property value
def get_prop(elem, pset_name, prop_name):
    psets = ifcopenshell.util.element.get_psets(elem)
    if pset_name in psets:
        return psets[pset_name].get(prop_name)
    # search across all psets if not found
    for ps, props in psets.items():
        if prop_name in props:
            return props[prop_name]
    return None

# Map spaces to storeys
space_to_storey = {}
for rel in f.by_type("IfcRelAggregates"):
    parent = rel.RelatingObject
    if parent.is_a("IfcBuildingStorey"):
        for child in rel.RelatedObjects:
            if child.is_a("IfcSpace"):
                space_to_storey[child] = parent.Name

print("Spaces per storey count:")
for s_name in storeys:
    cnt = sum(1 for sp, st in space_to_storey.items() if st == s_name)
    print(f"  {s_name}: {cnt}")

print("\n" + "="*50)
print("1. AREA COMPLETENESS (1.korrus & 2.korrus)")
# Context: "Question-defined area-label sums use valid decimal-comma AR_Ruum.120_Pindala values as m²; invalid values remain invalid."
for s_name in ['1.korrus', '2.korrus']:
    s_spaces = [sp for sp, st in space_to_storey.items() if st == s_name]
    valid_areas = []
    invalid_entries = []
    for sp in s_spaces:
        val = get_prop(sp, "AR_Ruum", "120_Pindala")
        val_str = str(val).strip() if val is not None else ""
        # check decimal comma
        # replace comma with dot
        val_clean = val_str.replace(",", ".")
        try:
            area_flt = float(val_clean)
            valid_areas.append((sp.Name, area_flt))
        except ValueError:
            invalid_entries.append((sp.Name, val_str))
    
    print(f"Storey {s_name}:")
    print(f"  Total spaces: {len(s_spaces)}")
    print(f"  Valid area entries: {len(valid_areas)}, Subtotal: {sum(a for _, a in valid_areas):.2f} m²")
    print(f"  Invalid entries: {invalid_entries}")

# Check room 23-2 specifically
sp_23_2 = next((sp for sp in all_spaces if sp.Name == "23-2"), None)
if sp_23_2:
    val_23_2 = get_prop(sp_23_2, "AR_Ruum", "120_Pindala")
    print(f"Room 23-2 reported area label: {val_23_2}")

print("\n" + "="*50)
print("2. ASSIGNMENT QUALITY (Flat label 1)")
# Flat label: AR_Ruum.722_Eluruumi_number
flat1_spaces = []
for sp in all_spaces:
    fl = str(get_prop(sp, "AR_Ruum", "722_Eluruumi_number")).strip()
    if fl == "1":
        cat = get_prop(sp, "Pset_SpaceCommon", "Category")
        flat1_spaces.append((sp.Name, cat, get_prop(sp, "AR_Ruum", "120_Pindala")))

print(f"Spaces with flat label 1 (count: {len(flat1_spaces)}):")
for name, cat, area in flat1_spaces:
    print(f"  Name: {name}, Category: {cat}, Area: {area}")

# Filter by standard category "Residential and Recreation"
res_flat1 = []
for name, cat, area in flat1_spaces:
    if cat == "Residential and Recreation":
        try:
            res_flat1.append(float(str(area).replace(",", ".")))
        except:
            pass
print(f"Residential and Recreation subset count: {len(res_flat1)}, sum: {sum(res_flat1):.2f} m²")

print("\n" + "="*50)
print("3. SPACE AND UNIT INVENTORY")
# Distinct nonblank flat labels, excluding "-"
flat_labels = set()
for sp in all_spaces:
    fl = str(get_prop(sp, "AR_Ruum", "722_Eluruumi_number")).strip()
    if fl and fl not in ["-", "None", "nan"]:
        flat_labels.add(fl)

print(f"Distinct nonblank flat labels (excluding '-'): {len(flat_labels)}")
print("Sample flat labels:", sorted(list(flat_labels))[:15])

# Heated vs Unheated
# Check Pset_SpaceCommon.IsHeated or similar
heated_counts = {"True": 0, "False": 0, "None": 0}
for sp in all_spaces:
    is_h = get_prop(sp, "Pset_SpaceCommon", "IsHeated")
    if is_h is True or str(is_h).lower() == "true":
        heated_counts["True"] += 1
    elif is_h is False or str(is_h).lower() == "false":
        heated_counts["False"] += 1
    else:
        heated_counts["None"] += 1
print(f"Heated counts: {heated_counts}")

# Pset_SpaceCommon.Category distribution
cats = {}
for sp in all_spaces:
    cat = str(get_prop(sp, "Pset_SpaceCommon", "Category")).strip()
    cats[cat] = cats.get(cat, 0) + 1
print("Categories distribution:")
for c, cnt in cats.items():
    print(f"  {c}: {cnt}")

print("\n" + "="*50)
print("4. SOURCE LIMITS & PROJECT PHASE")
# Check project phase
proj = f.by_type("IfcProject")[0]
print("Project name:", proj.Name, "Phase:", proj.Phase)
# Check room 3-1 security zone
sp_3_1 = next((sp for sp in all_spaces if sp.Name == "3-1"), None)
if sp_3_1:
    sec = get_prop(sp_3_1, "Pset_SpaceCommon", "SecurityZone")
    cat_3_1 = get_prop(sp_3_1, "Pset_SpaceCommon", "Category")
    custom_cat_3_1 = get_prop(sp_3_1, "AR_Ruum", "115_Kategooria")
    print(f"Room 3-1: SecurityZone='{sec}', Category='{cat_3_1}', 115_Kategooria='{custom_cat_3_1}'")

print("\n" + "="*50)
print("5. REQUIREMENTS VS EXPORT (Corridor 119, NetFloorArea)")
sp_119 = next((sp for sp in all_spaces if sp.Name == "119"), None)
if sp_119:
    print("Corridor 119 props:")
    psets_119 = ifcopenshell.util.element.get_psets(sp_119)
    for ps, props in psets_119.items():
        print(f"  {ps}: {props}")

# Check quantities (Qto_SpaceBaseQuantities)
for sp in [sp_3_1, sp_119]:
    if sp:
        qtos = ifcopenshell.util.element.get_psets(sp, qtos_only=True)
        print(f"QTOs for {sp.Name}: {qtos}")
