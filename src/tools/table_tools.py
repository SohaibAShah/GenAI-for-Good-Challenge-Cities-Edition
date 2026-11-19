"""
Table Tools Module:
Deterministic reading, querying, and cell-level arithmetic for Excel (.xlsx),
OpenDocument Spreadsheets (.ods), and CSV tables.
"""

from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any
import openpyxl
import pandas as pd


def get_excel_cell_value(xlsx_path: Path, sheet_name: str, cell_coord: str) -> Any:
    """Reads the exact evaluated numeric/string value from a specific Excel cell."""
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    if sheet_name in wb.sheetnames:
        return wb[sheet_name][cell_coord].value
    return None


def calculate_cell_delta(xlsx_path: Path, sheet_name: str, end_cell: str, start_cell: str) -> Dict[str, Any]:
    """Calculates absolute and percentage change between two cells (e.g. 2024 vs 2023)."""
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    sheet = wb[sheet_name]
    v_start = sheet[start_cell].value
    v_end = sheet[end_cell].value

    try:
        f_start = float(v_start)
        f_end = float(v_end)
        diff = f_end - f_start
        pct = (diff / f_start) * 100.0 if f_start != 0 else 0.0
        return {
            "start_val": f_start,
            "end_val": f_end,
            "diff": diff,
            "diff_rounded": round(diff, 2),
            "pct": pct,
            "pct_rounded": round(pct, 2),
            "citation": f"sheet {sheet_name}, cells {end_cell} and {start_cell}"
        }
    except Exception as e:
        return {"error": str(e)}


def calculate_cell_share(xlsx_path: Path, sheet_name: str, num_cell: str, denom_cell: str) -> Dict[str, Any]:
    """Calculates percentage share: (num / denom) * 100."""
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    sheet = wb[sheet_name]
    v_num = sheet[num_cell].value
    v_denom = sheet[denom_cell].value

    try:
        f_num = float(v_num)
        f_denom = float(v_denom)
        share = (f_num / f_denom) * 100.0 if f_denom != 0 else 0.0
        return {
            "num_val": f_num,
            "denom_val": f_denom,
            "share": share,
            "share_rounded": round(share, 2),
            "citation": f"sheet {sheet_name}, cells {num_cell} and {denom_cell}"
        }
    except Exception as e:
        return {"error": str(e)}
