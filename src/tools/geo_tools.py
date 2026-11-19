"""
Geo Tools Module:
Deterministic spatial operations for GeoJSON, GPKG, GML, and shapefiles.
Computes exact polygon areas, feature counts, and CRS re-projections.
"""

import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any
import geopandas as gpd
import pyproj
from shapely.geometry import shape
from shapely.ops import transform


def get_feature_area(geojson_path: Path, property_key: str, property_value: Any, target_epsg: str = "EPSG:27700") -> Optional[Dict[str, Any]]:
    """
    Finds feature where properties[property_key] == property_value,
    transforms to target_epsg, and calculates area in m² and hectares.
    """
    with open(geojson_path, "r", encoding="utf-8", errors="replace") as f:
        data = json.load(f)

    for feat in data.get("features", []):
        props = feat.get("properties", {})
        if str(props.get(property_key, "")).strip().lower() == str(property_value).strip().lower():
            geom = shape(feat["geometry"])
            project = pyproj.Transformer.from_crs("EPSG:4326", target_epsg, always_xy=True).transform
            geom_proj = transform(project, geom)
            
            area_m2 = geom_proj.area
            area_ha = area_m2 / 10000.0
            return {
                "property_key": property_key,
                "property_value": property_value,
                "target_epsg": target_epsg,
                "area_m2": area_m2,
                "area_ha": area_ha,
                "area_ha_rounded": round(area_ha, 2),
                "area_m2_rounded": round(area_m2, 2)
            }
    return None


def count_features_by_attribute(geojson_or_gpkg_path: Path, attribute_name: str) -> Dict[str, int]:
    """
    Counts frequency of each attribute value in a geospatial layer.
    """
    try:
        gdf = gpd.read_file(geojson_or_gpkg_path)
        if attribute_name in gdf.columns:
            return gdf[attribute_name].value_counts().to_dict()
    except Exception as e:
        print(f"[geo_tools error]: {e}")
    return {}
