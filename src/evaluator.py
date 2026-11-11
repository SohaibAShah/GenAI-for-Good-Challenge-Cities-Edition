"""
Evaluator Module:
Local offline validation harness benchmarking predictions against Train.csv.
Implements the competition scoring formula:
  score = (0.8 * correctness + 0.2 * correctness * evidence_support)
"""

import json
import re
from typing import Dict, List, Tuple
import pandas as pd


def extract_numbers(text: str) -> List[float]:
    """Extract all numbers (integers and floats) from text."""
    # Matches patterns like 1,964.06, 8.07, 45.45%, -2.5, etc.
    cleaned = text.replace(",", "")
    matches = re.findall(r"[-+]?\d*\.?\d+", cleaned)
    nums = []
    for m in matches:
        try:
            nums.append(float(m))
        except ValueError:
            pass
    return nums


def evaluate_sample(pred_answer: str, pred_evidence: str, gold_answer: str, gold_evidence_list: List[str]) -> Tuple[float, float, float]:
    """
    Evaluates a single prediction against gold reference.
    Returns:
      correctness (0, 0.5, 1.0)
      evidence_support (0, 0.5, 1.0)
      combined_score in [0, 1.0]
    """
    pred_ans_clean = pred_answer.lower()
    gold_ans_clean = gold_answer.lower()

    # 1. Number matching
    gold_nums = extract_numbers(gold_answer)
    pred_nums = extract_numbers(pred_answer)
    
    num_matches = 0
    for gn in gold_nums:
        # Check within 1% relative tolerance or 0.05 absolute tolerance
        if any(abs(pn - gn) <= max(0.05, abs(gn) * 0.01) for pn in pred_nums):
            num_matches += 1

    num_score = (num_matches / len(gold_nums)) if gold_nums else 1.0

    # 2. Key boolean / directional matching (e.g. "no", "yes", "higher", "rose", "fell", "neither")
    key_terms = ["no", "yes", "neither", "rose", "fell", "increased", "decreased", "higher", "lower", "match"]
    key_gold = [w for w in key_terms if re.search(r'\b' + w + r'\b', gold_ans_clean)]
    key_matches = sum(1 for w in key_gold if re.search(r'\b' + w + r'\b', pred_ans_clean))
    key_score = (key_matches / len(key_gold)) if key_gold else 1.0

    # Combined correctness
    raw_c = 0.7 * num_score + 0.3 * key_score
    if raw_c >= 0.85:
        c = 1.0
    elif raw_c >= 0.4:
        c = 0.5
    else:
        c = 0.0

    # 3. Evidence evaluation
    # Check if predicted evidence mentions key source files, sheets, cells, or properties in gold evidence
    gold_tokens = set()
    for ge in gold_evidence_list:
        tokens = re.findall(r'[a-zA-Z0-9_\-\.]+', ge.lower())
        gold_tokens.update([t for t in tokens if len(t) > 2])

    pred_ev_tokens = set(re.findall(r'[a-zA-Z0-9_\-\.]+', pred_evidence.lower()))
    ev_overlap = len(gold_tokens & pred_ev_tokens) / max(1, len(gold_tokens))

    if ev_overlap >= 0.5 and len(pred_evidence.strip()) > 10:
        e = 1.0
    elif ev_overlap >= 0.2 or len(pred_evidence.strip()) > 15:
        e = 0.5
    else:
        e = 0.0

    # Competition illustrated score formula
    score = 0.8 * c + 0.2 * c * e
    return c, e, score
