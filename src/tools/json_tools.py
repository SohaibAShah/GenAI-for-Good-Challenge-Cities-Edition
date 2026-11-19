"""
JSON Tools Module:
Deterministic query engine for JSON municipal registers (DCC.json, DLR.json, 3dbag, etc.).
"""

import json
from pathlib import Path
from typing import Dict, List, Optional, Any


def query_json_register(json_path: Path, match_key: str, match_value: Any) -> Optional[Dict[str, Any]]:
    """Finds an exact matching record in a JSON array/collection."""
    with open(json_path, "r", encoding="utf-8", errors="replace") as f:
        data = json.load(f)

    # Could be list or dict with 'features' or 'records'
    records = []
    if isinstance(data, list):
        records = data
    elif isinstance(data, dict):
        if "features" in data:
            records = [feat.get("properties", {}) for feat in data["features"]]
        elif "records" in data:
            records = data["records"]
        else:
            records = [data]

    for r in records:
        if str(r.get(match_key, "")).strip().lower() == str(match_value).strip().lower():
            return r
    return None


def aggregate_json_field(json_path: Path, field_name: str) -> Dict[str, Any]:
    """Computes value counts and totals for a specific field across a JSON register."""
    with open(json_path, "r", encoding="utf-8", errors="replace") as f:
        data = json.load(f)

    records = []
    if isinstance(data, list):
        records = data
    elif isinstance(data, dict) and "features" in data:
        records = [feat.get("properties", {}) for feat in data["features"]]

    counts = {}
    total = len(records)
    for r in records:
        val = str(r.get(field_name, "None")).strip()
        counts[val] = counts.get(val, 0) + 1

    percentages = {k: round((v / total) * 100.0, 2) for k, v in counts.items()} if total > 0 else {}
    return {
        "total_records": total,
        "counts": counts,
        "percentages": percentages
    }
