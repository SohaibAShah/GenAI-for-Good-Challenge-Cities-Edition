"""
Enhanced Source Reader:
Performs targeted keyword and entity slicing across PDFs, Excel, CSV, JSON, and GeoJSON.
Ensures that the exact relevant pages, rows, and cells are passed to the context
instead of arbitrary head truncations.
"""

import json
import re
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
import openpyxl
import pandas as pd
from pypdf import PdfReader

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
DATA_DIR = PROJECT_ROOT / "data/raw"
SOURCES_DIR = PROJECT_ROOT / "sources"


class EnhancedSourceReader:
    def __init__(self):
        manifest_p = DATA_DIR / "SourceManifest.csv"
        self.manifest = pd.read_csv(manifest_p, keep_default_na=False)
        self.sources_by_id = self.manifest.set_index("Source_ID").to_dict("index")
        self._pdf_cache: Dict[str, List[str]] = {}
        self._excel_cache: Dict[str, Dict[str, pd.DataFrame]] = {}

    def get_source_path(self, sid: str) -> Path:
        item = self.sources_by_id[sid]
        rel_file = item["File"]
        p = PROJECT_ROOT / rel_file
        if p.exists():
            return p
        fname = Path(rel_file).name
        p = SOURCES_DIR / fname
        if p.exists():
            return p
        raise FileNotFoundError(f"Source file {rel_file} not found.")

    def extract_relevant_context(self, sid: str, question: str, max_chars: int = 4000) -> Tuple[str, str]:
        """
        Extracts the most relevant textual slice from the source for the given question.
        Returns: (extracted_text, locator_hint)
        """
        if sid not in self.sources_by_id:
            return "", ""

        path = self.get_source_path(sid)
        fname = path.name
        suffix = path.suffix.lower()

        # Extract search keywords from question
        q_tokens = [w.lower().strip("?,.'\"") for w in question.split() if len(w) > 3 and w.lower() not in ["what", "which", "would", "could", "their", "there", "these", "about", "using", "under", "where", "please"]]

        # 1. PDF Handling
        if suffix == ".pdf":
            if sid not in self._pdf_cache:
                reader = PdfReader(path)
                self._pdf_cache[sid] = [p.extract_text() or "" for p in reader.pages]

            pages = self._pdf_cache[sid]
            # Score each page by keyword overlap
            scored = []
            for i, p_txt in enumerate(pages):
                score = sum(1 for tok in q_tokens if tok in p_txt.lower())
                scored.append((score, i + 1, p_txt))

            scored.sort(key=lambda x: x[0], reverse=True)
            top_page = scored[0] if scored else (0, 1, "")
            best_page_num = top_page[1]
            best_text = top_page[2]
            locator = f"page {best_page_num}"
            return f"--- [PDF: {fname}, Page {best_page_num}] ---\n{best_text[:max_chars]}", locator

        # 2. Excel / ODS Handling
        if suffix in [".xlsx", ".ods"]:
            try:
                engine = "odf" if suffix == ".ods" else "openpyxl"
                if sid not in self._excel_cache:
                    self._excel_cache[sid] = pd.read_excel(path, sheet_name=None, engine=engine)

                sheets = self._excel_cache[sid]
                # Find sheet with highest keyword overlap
                best_sheet_name = list(sheets.keys())[0]
                best_overlap = -1
                for sname, df in sheets.items():
                    s_text = f"{sname} " + " ".join(df.columns.astype(str)) + " " + " ".join(df.head(10).astype(str).values.flatten())
                    overlap = sum(1 for tok in q_tokens if tok in s_text.lower())
                    if overlap > best_overlap:
                        best_overlap = overlap
                        best_sheet_name = sname

                target_df = sheets[best_sheet_name]
                # Filter rows matching keywords if any
                matching_rows = target_df[target_df.astype(str).apply(lambda row: any(tok in " ".join(row).lower() for tok in q_tokens), axis=1)]
                if len(matching_rows) > 0:
                    slice_str = matching_rows.head(20).to_string(index=False)
                else:
                    slice_str = target_df.head(30).to_string(index=False)

                locator = f"sheet {best_sheet_name}"
                return f"--- [EXCEL: {fname}, Sheet: {best_sheet_name}] ---\n{slice_str[:max_chars]}", locator
            except Exception as e:
                return f"[Excel reading error: {e}]", "sheet data"

        # 3. CSV Handling
        if suffix in [".csv", ".tsv"]:
            try:
                sep = "\t" if suffix == ".tsv" else ";" if ";" in path.read_text(errors="ignore")[:500] else ","
                df = pd.read_csv(path, sep=sep, nrows=1000)
                # Match rows
                matches = df[df.astype(str).apply(lambda row: any(tok in " ".join(row).lower() for tok in q_tokens), axis=1)]
                if len(matches) > 0:
                    res_str = matches.head(20).to_string(index=False)
                else:
                    res_str = df.head(30).to_string(index=False)
                return f"--- [CSV: {fname}] ---\n{res_str[:max_chars]}", f"{fname} rows"
            except Exception as e:
                return f"[CSV reading error: {e}]", fname

        # 4. JSON / GeoJSON Handling
        if suffix in [".json", ".geojson"]:
            try:
                with open(path, "r", encoding="utf-8", errors="replace") as f:
                    data = json.load(f)
                if isinstance(data, list):
                    # Filter items matching tokens
                    matched_items = [item for item in data if any(tok in json.dumps(item).lower() for tok in q_tokens)]
                    sample = matched_items[:5] if matched_items else data[:5]
                    return f"--- [JSON: {fname}] ---\n{json.dumps(sample, indent=2)[:max_chars]}", f"{fname} records"
                elif isinstance(data, dict) and "features" in data:
                    matched_feats = [f for f in data["features"] if any(tok in json.dumps(f.get("properties", {})).lower() for tok in q_tokens)]
                    sample = matched_feats[:3] if matched_feats else data["features"][:3]
                    props = [f.get("properties", {}) for f in sample]
                    return f"--- [GeoJSON: {fname}] ---\n{json.dumps(props, indent=2)[:max_chars]}", f"{fname} features"
                else:
                    return f"--- [JSON: {fname}] ---\n{json.dumps(data, indent=2)[:max_chars]}", fname
            except Exception as e:
                return f"[JSON reading error: {e}]", fname

        # Default text fallback
        try:
            txt = path.read_text(encoding="utf-8", errors="replace")
            clean_txt = re.sub(r"<[^>]+>", " ", txt)
            return f"--- [DOC: {fname}] ---\n{clean_txt[:max_chars]}", fname
        except Exception as e:
            return f"[{fname}: {e}]", fname

    def build_targeted_context(self, source_ids: List[str], question: str, max_total_chars: int = 15000) -> Tuple[str, List[str]]:
        per_source = max(2500, max_total_chars // max(1, len(source_ids)))
        parts = []
        locators = []
        for sid in source_ids:
            txt, loc = self.extract_relevant_context(sid, question, max_chars=per_source)
            if txt:
                orig = self.sources_by_id.get(sid, {}).get("Original_File", "")
                parts.append(f"=== SOURCE: {sid} ({orig}) ===\n{txt}")
                locators.append(f"{sid} | {orig}, {loc}")
        return "\n\n".join(parts)[:max_total_chars], locators
