"""
Transit Tools Module:
Deterministic GTFS query engine for stops, routes, timetables, and transfer windows.
"""

import zipfile
from pathlib import Path
from typing import Dict, List, Optional, Any
import pandas as pd


def get_gtfs_stop_count(zip_path: Path) -> Dict[str, Any]:
    """Reads stops.txt from a GTFS zip archive and counts unique stop IDs."""
    with zipfile.ZipFile(zip_path) as z:
        with z.open("stops.txt") as f:
            df = pd.read_csv(f)
            total_rows = len(df)
            unique_stops = df["stop_id"].nunique()
            return {
                "total_rows": total_rows,
                "unique_stop_ids": unique_stops,
                "columns": df.columns.tolist()
            }


def check_transfer_feasibility(arrival_time: str, departure_time: str, min_transfer_minutes: int = 8) -> Dict[str, Any]:
    """Calculates elapsed minutes between two HH:MM timestamps and checks minimum transfer window."""
    h1, m1 = map(int, arrival_time.split(":"))
    h2, m2 = map(int, departure_time.split(":"))
    
    t1 = h1 * 60 + m1
    t2 = h2 * 60 + m2
    diff = t2 - t1
    feasible = diff >= min_transfer_minutes
    return {
        "arrival_time": arrival_time,
        "departure_time": departure_time,
        "transfer_minutes": diff,
        "min_required_minutes": min_transfer_minutes,
        "feasible": feasible
    }
