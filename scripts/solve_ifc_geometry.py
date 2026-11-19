import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element
from shapely.geometry import Polygon, MultiPolygon, box
from shapely.ops import unary_union
import numpy as np

settings = ifcopenshell.geom.settings()
settings.set(settings.USE_WORLD_COORDS, True)

f = ifcopenshell.open("sources/SRC_9d189c949620__1807_EP_AR_v18.ifc")

# Heated spaces in AR_Ruum
heated_true = 0
heated_false = 0
for sp in f.by_type("IfcSpace"):
    psets = ifcopenshell.util.element.get_psets(sp)
    ar = psets.get("AR_Ruum", {})
    val = ar.get("720_Köetav_pind")
    if val is True:
        heated_true += 1
    elif val is False:
        heated_false += 1
print(f"Heated true: {heated_true}, false: {heated_false}, total: {len(f.by_type('IfcSpace'))}")

def get_horizontal_footprint(space_elem):
    shape = ifcopenshell.geom.create_shape(settings, space_elem)
    verts = np.array(shape.geometry.verts).reshape(-1, 3)
    faces = np.array(shape.geometry.faces).reshape(-1, 3)
    
    # Project each triangular face onto XY plane
    polys = []
    for face in faces:
        pts = verts[face][:, :2]
        # check if triangle has non-zero area
        p = Polygon(pts)
        if p.is_valid and p.area > 1e-4:
            polys.append(p)
    u = unary_union(polys)
    # Exclude holes by taking exterior if Polygon, or union of exteriors
    if u.geom_type == 'Polygon':
        return Polygon(u.exterior)
    elif u.geom_type == 'MultiPolygon':
        return unary_union([Polygon(p.exterior) for p in u.geoms])
    return u

# Corridor 119
sp_119 = next((sp for sp in f.by_type("IfcSpace") if sp.Name == "119"), None)
if sp_119:
    footprint_119 = get_horizontal_footprint(sp_119)
    area_119 = footprint_119.area
    minx, miny, maxx, maxy = footprint_119.bounds
    bbox_area_119 = (maxx - minx) * (maxy - miny)
    overstatement = ((bbox_area_119 - area_119) / area_119) * 100.0
    charge = area_119 * 12.0
    print(f"Corridor 119 footprint area: {area_119:.4f} m² (rounded {area_119:.2f})")
    print(f"Corridor 119 bbox area: {bbox_area_119:.4f} m² (rounded {bbox_area_119:.2f})")
    print(f"Corridor 119 overstatement: {overstatement:.2f}%")
    print(f"Corridor 119 charge at €12/m²: €{charge:.2f}")

# Room 3-1 & Room 3-3
sp_3_1 = next((sp for sp in f.by_type("IfcSpace") if sp.Name == "3-1"), None)
sp_3_3 = next((sp for sp in f.by_type("IfcSpace") if sp.Name == "3-3"), None)
if sp_3_1 and sp_3_3:
    fp_3_1 = get_horizontal_footprint(sp_3_1)
    fp_3_3 = get_horizontal_footprint(sp_3_3)
    area_3_1 = fp_3_1.area
    psets_3_1 = ifcopenshell.util.element.get_psets(sp_3_1)
    reported_3_1 = psets_3_1.get("AR_Ruum", {}).get("120_Pindala")
    print(f"Room 3-1 modelled area: {area_3_1:.4f} m² (rounded {area_3_1:.2f}), reported label: {reported_3_1}")
    sep = fp_3_1.distance(fp_3_3)
    touches = fp_3_1.touches(fp_3_3)
    print(f"Room 3-1 and 3-3 distance: {sep:.4f} m (rounded {sep:.2f}), touches: {touches}")
