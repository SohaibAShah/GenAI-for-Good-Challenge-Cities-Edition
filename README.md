# GenAI for Good Challenge: Cities Edition

A tool-augmented, local-LLM question-answering pipeline for the **[Zindi GenAI for Good Challenge: Cities Edition (Phase 1 Technical Assessment)](https://zindi.world/competitions/GenAI-for-Good-Challenge)** hosted in partnership with **IEEE Humanitarian Technologies** and the **United Nations Development Programme (UNDP)**.

The system answers **600 technical municipal questions across 155 urban-data cases** spanning three equally weighted domains—**Transport**, **Urban Greenery**, and **Buildings & Energy**—using deterministic native-format readers paired with a local **Qwen2.5-1.5B** generative model (`<= 3B` parameter cap) via Ollama.

---

## Architecture & Workflow

Rather than relying on unconstrained LLM generation—which frequently hallucinates calculations on 60-column workbooks, GIS geometries, and point clouds—the pipeline decouples **exact data extraction** from **natural-language synthesis**:

```text
Question + Context + Source_IDs
        │
        ▼
┌──────────────────────────────────────────────────────────┐
│  ToolOrchestrator (src/tools/orchestrator.py)            │
│  Native-format deterministic readers & calculators:      │
│   • GIS Vectors (GeoJSON, GeoPackage, EPSG projections)  │
│   • Rasters & LiDAR (GeoTIFF, LAZ point clouds)          │
│   • 3D / BIM (IFC building models, CityJSON / 3DBAG)     │
│   • Transit & Graphs (GTFS feeds, SQLite street graphs)  │
│   • Spreadsheets & Docs (XLSX, ODS, CSV, PDF excerpts)   │
└──────────────────────────┬───────────────────────────────┘
                           │ Verified measurements, counts,
                           │ & pinpoint source locators
                           ▼
┌──────────────────────────────────────────────────────────┐
│  Local Generative Model (Ollama: qwen2.5:1.5b, 1.54B)    │
│  • Single call per question (temp=0, seed=42)            │
│  • Synthesizes concise, single-paragraph answers         │
│  • Preserves all exact numbers, units, and conclusions   │
└──────────────────────────┬───────────────────────────────┘
                           │
                           ▼
┌──────────────────────────────────────────────────────────┐
│  Formatter & Verifier (scripts/verify_submission.py)     │
│  • Dual-token evidence (- SOURCE_ID | locator | claim)   │
│  • Pure Unix LF (\n), UTF-8 without BOM, < 256.0 KiB     │
└──────────────────────────────────────────────────────────┘
```

---

## Competition Constraints & Compliance

| Constraint | Requirement | Implementation |
| :--- | :--- | :--- |
| **Model Parameter Cap** | Single generative model $\le 3\text{B}$ parameters | `qwen2.5:1.5b` (1.54B parameters via Ollama) |
| **Call & Token Budget** | $\le 15$ calls and $\le 12{,}000$ generated tokens / question | 1–2 calls, $< 220$ generated tokens / question |
| **Submission Format** | Exact `Test.csv` order, `## <ID>` + `### Evidence` | Validated across all 600 Test IDs |
| **Evidence Schema** | `- SOURCE_ID \| locator \| supported claim` | Single `SRC_*` ID per bullet, up to 2 bullets per multi-element Q |
| **Payload Limit** | Strictly $< 256.0\text{ KiB}$, Unix LF, UTF-8 no BOM | Enforced automatically (`~248 KiB`, 0 errors) |

---

## Repository Structure

```text
GenAI-for-Good-Challenge-Cities-Edition/
├── src/
│   ├── evaluator.py                 # Local evaluation metric (0.8*c + 0.2*c*e)
│   ├── prompt_builder.py            # System & user prompt templates
│   ├── source_reader.py             # Base native file readers
│   ├── enhanced_source_reader.py    # Extended PDF, ODS, XLSX, and XML readers
│   ├── tools/
│   │   ├── orchestrator.py          # Central ToolOrchestrator dispatcher
│   │   ├── geo_tools.py             # GeoJSON / GPKG CRS & area utilities
│   │   ├── table_tools.py           # Excel/ODS cell & delta helpers
│   │   ├── json_tools.py            # JSON register aggregation
│   │   ├── transit_tools.py         # GTFS stop & transfer feasibility checks
│   │   └── evidence_formatter.py    # Strict bullet & character normalization
│   └── solvers/                     # Domain-specific deterministic readers/solvers
├── scripts/
│   ├── generate_model_submission.py # End-to-end Qwen2.5-1.5B + ToolOrchestrator pipeline
│   ├── verify_submission.py         # Strict format, encoding, ID, and size validator
│   └── ...                          # Diagnostic, audit, and coverage scripts
├── submissions/                     # Generated & verified submission files
├── DAILY_SUBMISSION_LOG.md          # Chronological score log & post-mortems
├── requirements.txt                 # Python dependencies
├── AllowedDatasets.csv              # Permitted external/competition datasets
├── SourceManifest.csv               # Source ID to file metadata mapping
└── SampleSubmission.md              # Official submission template
```

---

## Quickstart & Reproducibility

### 1. Environment Setup

```bash
pip install -r requirements.txt
```

Ensure [Ollama](https://ollama.com/) is installed and running locally with the $\le 3\text{B}$ model pulled:

```bash
ollama serve
ollama pull qwen2.5:1.5b
```

### 2. Data Placement

Place the competition files (`Test.csv`, `Train.csv`, `SourceManifest.csv`, and extracted `sources/` directory from `SourceMaterials.zip`) in the repository root.

### 3. Generate Model-Backed Submission

Run the end-to-end pipeline (`ToolOrchestrator` extraction + `qwen2.5:1.5b` answer generation + automated verification):

```bash
python scripts/generate_model_submission.py
```

To run a quick smoke test on the first 10 questions:

```bash
python scripts/generate_model_submission.py --limit 10
```

### 4. Verify Submission Integrity

```bash
python scripts/verify_submission.py submissions/sub_day10_top10_mastery.md Test.csv
```

---

## Iterative Engineering & Evaluation Metric

The competition scores each required answer element $i$ using:

$$s_i = 0.8 \, c_i + 0.2 \, c_i \cdot e_i, \quad c_i, e_i \in \{0, 0.5, 1\}$$

where $c_i$ is factual/unit correctness and $e_i$ is evidence support. Key engineering lessons captured across our iterations (see [`DAILY_SUBMISSION_LOG.md`](DAILY_SUBMISSION_LOG.md)):

1. **Tool-First Grounding (`0.0441` $\to$ `0.4863`)**: Replacing pure-LLM arithmetic with deterministic native-format extraction eliminated unit mismatches and hallucinated statistics.
2. **Eliminating Answer Truncation (`0.6365` $\to$ `0.6697`)**: Removing hard character cuts ensured secondary sub-questions and qualitative explanations were never clipped mid-sentence.
3. **Single-SID & ASCII Normalization**: Standardizing every evidence bullet to a single `SRC_*` identifier and normalizing typographic characters prevented backend parser exceptions.
4. **Dual-Element Evidence Budgeting (`0.6697` $\to$ `0.6802+`)**: Allocating 2 targeted evidence bullets for multi-element questions while trimming redundant locator bloat keeps total payload under `256 KiB` while supporting every claim.
