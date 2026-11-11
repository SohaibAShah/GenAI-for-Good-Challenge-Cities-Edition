"""
Source Reader Module:
Resolves Source_IDs to files in sources/ and extracts structured text/tables.
"""

import json
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Dict, List, Optional
import pandas as pd

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
DATA_DIR = PROJECT_ROOT / "data/raw"
SOURCES_DIR = PROJECT_ROOT / "sources"


class SourceReader:
    def __init__(self, manifest_path: Optional[Path] = None, sources_dir: Optional[Path] = None):
        self.sources_dir = sources_dir or SOURCES_DIR
        manifest_p = manifest_path or (DATA_DIR / "SourceManifest.csv")
        self.manifest = pd.read_csv(manifest_p, keep_default_na=False)
        self.sources_by_id = self.manifest.set_index("Source_ID").to_dict("index")
        self._cache: Dict[str, str] = {}

    def get_source_path(self, source_id: str) -> Path:
        if source_id not in self.sources_by_id:
            raise KeyError(f"Source ID '{source_id}' not found in SourceManifest.")
        item = self.sources_by_id[source_id]
        
        # Check standard paths
        rel_file = item["File"]
        p = PROJECT_ROOT / rel_file
        if p.exists():
            return p
        
        # Check by basename in sources_dir
        fname = Path(rel_file).name
        p = self.sources_dir / fname
        if p.exists():
            return p
            
        raise FileNotFoundError(f"File for {source_id} not found at {rel_file} or in {self.sources_dir}")

    def extract_text(self, source_id: str, max_chars: int = 25000) -> str:
        if source_id in self._cache:
            return self._cache[source_id][:max_chars]

        path = self.get_source_path(source_id)
        suffix = path.suffix.lower()
        extracted = ""

        try:
            if suffix == ".pdf":
                from pypdf import PdfReader
                reader = PdfReader(path)
                pages = []
                for i, page in enumerate(reader.pages):
                    t = page.extract_text() or ""
                    pages.append(f"--- PAGE {i+1} ---\n{t}")
                extracted = "\n".join(pages)

            elif suffix == ".xlsx":
                sheets = pd.read_excel(path, sheet_name=None)
                parts = []
                for sname, df in sheets.items():
                    parts.append(f"--- SHEET: {sname} (shape: {df.shape}) ---")
                    # Show head and non-empty columns
                    parts.append(df.head(50).to_string(index=False))
                extracted = "\n\n".join(parts)

            elif suffix == ".ods":
                with zipfile.ZipFile(path) as z:
                    extracted = " ".join(ET.fromstring(z.read("content.xml")).itertext())

            elif suffix in [".csv", ".tsv"]:
                sep = "\t" if suffix == ".tsv" else ","
                df = pd.read_csv(path, sep=sep, nrows=100)
                extracted = f"--- CSV HEAD ({df.shape[0]} rows shown, columns: {df.columns.tolist()}) ---\n"
                extracted += df.to_string(index=False)

            elif suffix in [".geojson", ".json"]:
                with open(path, "r", encoding="utf-8", errors="replace") as f:
                    data = json.load(f)
                if isinstance(data, dict) and "features" in data:
                    num_feat = len(data["features"])
                    sample_props = [f.get("properties", {}) for f in data["features"][:5]]
                    extracted = f"GeoJSON with {num_feat} features. Sample feature properties:\n"
                    extracted += json.dumps(sample_props, indent=2)
                else:
                    extracted = json.dumps(data, indent=2)[:max_chars]

            else:
                raw = path.read_text(encoding="utf-8", errors="replace")
                extracted = re.sub(r"<[^>]+>", " ", raw)

        except Exception as e:
            extracted = f"[Extraction error for {path.name}: {e}]"

        self._cache[source_id] = extracted
        return extracted[:max_chars]

    def build_context_for_question(self, source_ids: List[str], max_total_chars: int = 24000) -> str:
        per_source = max(2000, max_total_chars // max(1, len(source_ids)))
        parts = []
        for sid in source_ids:
            if sid in self.sources_by_id:
                meta = self.sources_by_id[sid]
                orig_name = meta.get("Original_File", "")
                text = self.extract_text(sid, max_chars=per_source)
                parts.append(f"=== SOURCE: {sid} | Original File: {orig_name} ===\n{text}")
        return "\n\n".join(parts)[:max_total_chars]
