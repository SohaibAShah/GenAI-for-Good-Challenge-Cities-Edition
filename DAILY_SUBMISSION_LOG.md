# Daily Submission Log & Performance Ledger

**Competition**: [Zindi - GenAI for Good Challenge: Cities Edition](https://zindi.world/competitions/GenAI-for-Good-Challenge)  
**Budget**: Max **1 submission / day** | Max **20 submissions total**

---

## Daily Submissions Record

| Day # | Date (UTC) | Submission Filename | Model / Pipeline Description | Offline CV Score | Public LB Score | Rank & Delta | Notes & Post-Mortem |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **Day 1** | 2026-11-11 | `Zindi_GenAI_Cities_Day1_Submission.md` | `qwen2.5:1.5b` (1.54B params, $\le 3\text{B}$ compliant) + hybrid source context retrieval + pre-flight linter | `0.3556` (Train.csv) | *Pending User Upload* | *Pending* | Passes all 4 verification gates: 225.3 KiB (<256 KiB limit), 600/600 Test IDs, UTF-8 LF only. |

---

## Daily Checklist (Run Before Using Today's 1-Quota)
- [x] 1. All questions in `Test.csv` are covered exactly once (`## <Test ID>`).
- [x] 2. Each section contains both answer text and a populated `### Evidence` block.
- [x] 3. Evidence lines follow `- SOURCE_ID | locator | claim` using real source IDs.
- [x] 4. File encoding is strictly UTF-8 (no BOM).
- [x] 5. Line endings are strictly Unix LF (`\n`).
- [x] 6. File size is comfortably below the 256 KiB limit (225.30 KiB, 30.7 KiB safety buffer).
- [x] 7. Ran `python scripts/verify_submission.py <file>.md data/raw/Test.csv` -> Passed with 0 errors & 0 warnings.
- [x] 8. Local validation against `Train.csv` completed (Score: 0.3556).
- [x] 9. User confirmed submission file ready in Windows `Downloads`.
