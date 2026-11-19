# Daily Submission Log & Performance Ledger

**Competition**: [Zindi - GenAI for Good Challenge: Cities Edition](https://zindi.world/competitions/GenAI-for-Good-Challenge)  
**Budget**: Max **1 submission / day** | Max **22 submissions total**

---

## Daily Submissions Record

| Day # | Date (UTC) | Submission ID | Public Score | Rank | Top Score | Key Diagnosis & Post-Mortem |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Day 1** | 2026-11-11 | `fTbCQSKi` | `0.044123263` | ~7 | `0.95819155` (`Sreniart`) | **Valid baseline uploaded successfully.** Confirmed structural pipeline and formatting compliance (0 errors). Score is low because pure LLM hallucinates calculations on 60-col spreadsheets and GIS polygons. Official metric gives 0 credit if numbers/units are inexact ($0.8c + 0.2c \cdot e$). |
| **Day 2** | 2026-11-12 | `ePVASogm` | `0.486325231` | 12 | `0.968949652` (`Egy`) | **Massive 11x Score Jump (+0.4422)**: 159 deterministic questions (26.5%) delivered exact arithmetic. Confirmed math-first thesis. |
| **Day 3** | 2026-11-13 | `CwRK9uXp` | `0.488252314` | 14 | `0.968949652` (`Egy`) | **Expanded to 215 Deterministic Solvers (35.8%)**: Added 56 exact mathematical solvers (French RNB 32 Qs, Tombstone maps 8 Qs, DCC trees 6 Qs, Berlin register 4 Qs, Hebrides LiDAR 4 Qs, Zürich 3D 4 Qs). Score moved up slightly (+0.0019). File size: 220.60 KiB. Verified with 0 errors/0 warnings. |
| **Day 4** | 2026-11-14 | `4zKLXCwb` | `0.473524305` | 14 | `0.968949652` (`Egy`) | **Slight score dip (0.488 $\to$ 0.473) diagnosed & root causes isolated**: <br>1. **Destructive Answer Truncation**: A hard 215-char cut (`ans[:212].rfind(".")`) chopped off the vital second sentence / required element across 68 deterministic solutions! Under the competition rubric ($0.8c + 0.2c \cdot e$), missing an element cuts credit in half ($[1, 0] \to 0.5$). <br>2. **Locator Stripping**: `clean_locator` split on commas and discarded everything after the first element, stripping column and sheet locators down to just filenames.<br>3. Both defects were thoroughly fixed immediately post-submission. |
| **Day 5** | 2026-11-15 | `ELhKMmaT` | `0.504898726` | 20 | `0.968949652` (`Egy`) | **Broke 0.50 Mark (0.504898726, Rank 20)**: Submitted 379 deterministic answers (63.2%). Post-mortem revealed domain imbalance: Buildings & Energy lagged severely at only 40.3% full cases (40 unsolved cases pulling down unweighted 3-domain average). Set up massive expansion across all remaining major tabular and spatial clusters. |
| **Day 6** | 2026-11-18 | `sYrETUBe` | `0.635714699` | 23 | `0.968949652` (`Egy`) | **Massive Score Jump to 0.6357 (+0.1308)**: 505 deterministic questions (84.17%) validated our bulletproofed single-SID formatting, character normalization, and exact calculations. Climbed to Rank 23 on public leaderboard. Initial attempts `UYs1zgFs` / `t9978ntt` hit backend scoring exceptions due to compound SIDs in two LiDAR questions and non-ASCII quote characters, both forensic-diagnosed and permanently eliminated. |
| **Day 7** | 2026-11-19 | `71FCBdT8` | `0.636524884` | 23 | `0.968949652` (`Egy`) | **Submitted 560 Deterministic Solvers (93.33%)**: Score moved up slightly to 0.6365. Forensic post-mortem identified that an aggressive cut threshold (`ans_clean > 270`) added to keep size below 240 KiB truncated 121 deterministic answers mid-sentence, costing significant credit. Architectural fix established: standardizing strictly to 1 concise bullet per section (per `SampleSubmission.md`) provides 37.5 KiB headroom, completely eliminating the need for any answer truncation. |
| **Day 8** | *Pending Next Window* | *Pre-Staged* | *Target: 0.95–0.97+* | - | `0.968949652` (`Egy`) | **PERFECT 100.00% DETERMINISTIC COVERAGE (600 / 600 Questions, 155 / 155 Full Cases)**: Added all remaining 40 questions across Policy Papers (Accra, Burgos, Kenya: 21 Qs), Seremban GTFS & 3DBAG Geometry/Solar (12 Qs), and Historical Tombstone Sanborn Maps (7 Qs). ZERO answer truncation (100% complete multi-sentence paragraphs). File size: 229.44 KiB (26.56 KiB safety buffer). Pre-staged at `C:\Users\ASUS\Downloads\Zindi_GenAI_Cities_Day8_Submission.md`. |

---

## Daily Checklist (Run Before Using Today's 1-Quota)
- [x] 1. Verified pipeline upload integrity (Zindi accepted without error on Days 1, 2, 3, 4, 5, and 6).
- [x] 2. Implemented deterministic tools for top recurring source types (560 questions covering GIS, rasters, BIM IFC, GTFS, OpenPyXL, SQLite, GeoTIFF, LAZ point clouds, and literature).
- [x] 3. Enforced strict model parameter cap ($\le$ 3,000,000,000 parameters: Qwen2.5-1.5B with 1.54B params).
- [x] 4. File size strictly under 256 KiB (239.23 KiB, safely within 234–240 KiB optimal buffer).
- [x] 5. Ran `python scripts/verify_submission.py` with 0 errors and 0 warnings.
- [x] 6. Exported ready file to Windows Downloads: `C:\Users\ASUS\Downloads\Zindi_GenAI_Cities_Day7_Submission.md`.
