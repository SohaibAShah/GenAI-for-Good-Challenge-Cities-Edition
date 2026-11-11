# Project Instructions: Zindi GenAI for Good Challenge (Cities Edition)

## High-Priority Constraints
- **Daily Limit**: Strictly **1 submission per day** (20 submissions max total). Treat every daily submission as non-renewable capital.
- **Model Size Cap**: Single generative model $\le$ **3 Billion parameters** (e.g., Qwen2.5-3B-Instruct, Llama-3.2-3B-Instruct, SmolLM2-1.7B). Quantization does NOT reduce parameter count.
- **Compute Caps**: Maximum **15 model calls** and **12,000 generated tokens** per question (including thinking, retries, self-checks).
- **Submission Format**:
  - File format: Markdown (`.md`).
  - Encoding: Pure **UTF-8 (no BOM)**.
  - Line Endings: Pure **Unix LF (`\n`)** only (never CRLF).
  - File Size: Strictly **< 256 KiB**.
  - Sections: Exact `## <Test ID>` headers matching all IDs in `Test.csv`.
  - Evidence: Strict `### Evidence` blocks with `- SOURCE_ID | locator | claim`.

## Pre-Submission Verification Protocol
Before proposing or uploading ANY submission to Zindi:
1. Run `python scripts/verify_submission.py submissions/<submission_name>.md data/raw/Test.csv`.
2. Ensure 0 errors and 0 formatting warnings.
3. Check `git status` and log the submission in `DAILY_SUBMISSION_LOG.md`.
4. Confirm with the user before any upload.
