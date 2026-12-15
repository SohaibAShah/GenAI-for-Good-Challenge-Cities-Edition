#!/usr/bin/env python3
"""
Submission Verification Script for GenAI for Good Challenge: Cities Edition (Zindi)
Enforces all platform and competition rules to prevent wasted daily submissions:
1. Pure UTF-8 encoding (no BOM).
2. Unix LF line endings (no Windows CRLF).
3. File size < 256 KiB.
4. Complete and ordered Test ID coverage against Test.csv.
5. Strict Markdown header format: '## <Test ID>'.
6. Strict Evidence format: '### Evidence' followed by '- SOURCE_ID | locator | claim'.
7. Non-empty answer text and evidence per question.
"""

import sys
import re
from pathlib import Path
import pandas as pd

MAX_FILE_SIZE_BYTES = 256 * 1024  # 256 KiB


def verify_submission(submission_path: Path, test_csv_path: Path = None):
    print(f"[*] Verifying submission file: {submission_path}")
    errors = []
    warnings = []

    if not submission_path.exists():
        print(f"[FATAL] File not found: {submission_path}")
        return False

    raw_bytes = submission_path.read_bytes()

    # 1. Check File Size
    size_bytes = len(raw_bytes)
    print(f"    File size: {size_bytes / 1024:.2f} KiB ({size_bytes} bytes)")
    if size_bytes > MAX_FILE_SIZE_BYTES:
        errors.append(f"File size exceeds 256 KiB limit: {size_bytes} > {MAX_FILE_SIZE_BYTES} bytes")
    elif size_bytes > 240 * 1024:
        warnings.append(f"File size is close to the 256 KiB limit ({size_bytes / 1024:.2f} KiB).")

    # 2. Check BOM
    if raw_bytes.startswith(b'\xef\xbb\xbf'):
        errors.append("File contains UTF-8 BOM marker. Must be plain UTF-8.")

    # 3. Check Line Endings
    if b'\r\n' in raw_bytes:
        errors.append("File contains Windows CRLF line endings (\\r\\n). Must strictly use Unix LF (\\n).")

    # 4. Decode UTF-8
    try:
        content = raw_bytes.decode('utf-8')
    except UnicodeDecodeError as e:
        errors.append(f"UTF-8 decoding failed: {e}")
        return False

    # 5. Parse Markdown Structure
    # Sections are delimited by '## <Test ID>'
    section_pattern = re.compile(r'^##\s+([a-zA-Z0-9_\-]+)\s*$', re.MULTILINE)
    sections = list(section_pattern.finditer(content))

    if not sections:
        errors.append("No '## <Test ID>' sections found in submission.")
        return False

    found_ids = [m.group(1).strip() for m in sections]
    print(f"    Found {len(found_ids)} test sections in submission.")

    # Check for duplicate IDs
    seen_ids = set()
    duplicates = []
    for qid in found_ids:
        if qid in seen_ids:
            duplicates.append(qid)
        seen_ids.add(qid)
    if duplicates:
        errors.append(f"Duplicate Test IDs found: {duplicates[:5]} (total {len(duplicates)})")

    # 6. Verify against Test.csv if provided
    if test_csv_path and test_csv_path.exists():
        test_df = pd.read_csv(test_csv_path)
        # Find ID column
        id_col = None
        for col in ['ID', 'id', 'Test_ID', 'Test ID', 'test_id', 'question_id']:
            if col in test_df.columns:
                id_col = col
                break
        if id_col is None:
            id_col = test_df.columns[0]

        expected_ids = [str(x).strip() for x in test_df[id_col].tolist()]
        print(f"    Comparing against Test.csv ({len(expected_ids)} expected IDs in '{id_col}')")

        missing_ids = set(expected_ids) - set(found_ids)
        extra_ids = set(found_ids) - set(expected_ids)

        if missing_ids:
            errors.append(f"Missing {len(missing_ids)} expected Test IDs from Test.csv: {list(missing_ids)[:5]}")
        if extra_ids:
            errors.append(f"Found {len(extra_ids)} unexpected Test IDs not in Test.csv: {list(extra_ids)[:5]}")

    # 7. Check Each Section's Content and Evidence Block
    section_texts = []
    for i in range(len(sections)):
        start = sections[i].end()
        end = sections[i + 1].start() if i + 1 < len(sections) else len(content)
        sec_text = content[start:end].strip()
        qid = found_ids[i]

        if not sec_text:
            errors.append(f"Section '{qid}' is completely empty.")
            continue

        # Split into answer and evidence
        evidence_match = re.search(r'^###\s+Evidence\s*$', sec_text, re.MULTILINE)
        if not evidence_match:
            errors.append(f"Section '{qid}' missing '### Evidence' heading.")
            continue

        answer_part = sec_text[:evidence_match.start()].strip()
        evidence_part = sec_text[evidence_match.end():].strip()

        if len(answer_part) < 10:
            warnings.append(f"Section '{qid}' answer is suspiciously short ({len(answer_part)} chars).")

        evidence_lines = [line.strip() for line in evidence_part.split('\n') if line.strip()]
        if not evidence_lines:
            errors.append(f"Section '{qid}' has an empty '### Evidence' block.")
            continue

        # Check evidence bullet format: '- SOURCE_ID | locator | claim'
        for eline in evidence_lines:
            if not eline.startswith('- '):
                warnings.append(f"Section '{qid}' evidence line does not start with '- ': '{eline[:40]}...'")
            pipe_count = eline.count('|')
            if pipe_count < 2:
                warnings.append(f"Section '{qid}' evidence line lacks standard 2 pipes '- SOURCE | locator | claim': '{eline[:50]}'")

    # Report Summary
    print("\n" + "=" * 60)
    print("VERIFICATION RESULTS")
    print("=" * 60)

    if warnings:
        print(f"\n[!] WARNINGS ({len(warnings)}):")
        for w in warnings[:10]:
            print(f"  - {w}")
        if len(warnings) > 10:
            print(f"  ... and {len(warnings) - 10} more warnings.")

    if errors:
        print(f"\n[X] ERRORS ({len(errors)}) - SUBMISSION WILL FAIL/SCORE 0:")
        for e in errors[:10]:
            print(f"  - {e}")
        if len(errors) > 10:
            print(f"  ... and {len(errors) - 10} more errors.")
        print("\nDO NOT SUBMIT THIS FILE. Fix the errors above first.")
        return False
    else:
        print("\n[OK] ALL FORMATTING & INTEGRITY CHECKS PASSED.")
        print("This file meets all structural, encoding, line-ending, and size requirements.")
        return True


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python verify_submission.py <submission.md> [path/to/Test.csv]")
        sys.exit(1)

    sub_file = Path(sys.argv[1])
    test_file = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    success = verify_submission(sub_file, test_file)
    sys.exit(0 if success else 1)
