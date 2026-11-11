#!/usr/bin/env python3
"""
Test Pipeline on Train.csv:
Loads Train.csv questions, extracts source excerpts, queries Ollama,
evaluates using the official scoring rubric, and displays the diagnostics.
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path("/home/syed/PhD/Zindigi_Cities")
sys.path.insert(0, str(PROJECT_ROOT))

from src.source_reader import SourceReader
from src.prompt_builder import SYSTEM_PROMPT, build_user_prompt
from src.evaluator import evaluate_sample

OLLAMA_URL = os.getenv("MUNICIPAL_QA_OLLAMA_URL", "http://127.0.0.1:11434").rstrip("/")


def query_ollama(model: str, messages, temperature=0.0):
    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": temperature,
            "seed": 42,
            "num_ctx": 8192,
            "num_predict": 512
        }
    }
    req = urllib.request.Request(
        f"{OLLAMA_URL}/api/chat",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        res = json.load(resp)
        return res["message"]["content"]


def run_train_benchmark(model_name: str = "qwen2.5:1.5b"):
    reader = SourceReader()
    train_df = pd.read_csv(PROJECT_ROOT / "data/raw/Train.csv")

    results = []
    print(f"[*] Starting Train.csv Benchmark with {model_name} on {len(train_df)} examples...")

    for idx, row in train_df.iterrows():
        qid = row["ID"]
        domain = row["Domain"]
        question = row["Question"]
        context = row["Context"]
        gold_answer = row["Answer"]
        gold_ev_list = json.loads(row["Evidence"])
        source_ids = json.loads(row["Source_IDs"])

        print(f"\n[{idx+1}/{len(train_df)}] ID: {qid} | Domain: {domain}")
        print(f"    Q: {question[:80]}...")

        t0 = time.time()
        # 1. Extract source context
        src_context = reader.build_context_for_question(source_ids, max_total_chars=18000)

        # 2. Build Prompt
        user_prompt = build_user_prompt(question, context, src_context)
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt}
        ]

        # 3. Query Model
        try:
            pred_response = query_ollama(model_name, messages)
        except Exception as e:
            print(f"    [ERROR querying Ollama]: {e}")
            pred_response = f"Error: {e}\n\n### Evidence\n- {source_ids[0]} | none | error"

        dt = time.time() - t0

        # 4. Parse response into answer and evidence
        if "### Evidence" in pred_response:
            parts = pred_response.split("### Evidence")
            pred_ans = parts[0].strip()
            pred_ev = parts[1].strip()
        else:
            pred_ans = pred_response.strip()
            pred_ev = ""

        # 5. Evaluate
        c, e, score = evaluate_sample(pred_ans, pred_ev, gold_answer, gold_ev_list)
        print(f"    Done in {dt:.2f}s | Correctness: {c} | Evidence: {e} | Score: {score:.3f}")
        print(f"    Pred Answer: {pred_ans[:120]}...")
        print(f"    Gold Answer: {gold_answer[:120]}...")

        results.append({
            "ID": qid,
            "Domain": domain,
            "Correctness": c,
            "Evidence": e,
            "Score": score,
            "Time_s": dt,
            "Pred_Answer": pred_ans,
            "Pred_Evidence": pred_ev,
            "Gold_Answer": gold_answer
        })

    res_df = pd.DataFrame(results)
    mean_score = res_df["Score"].mean()
    mean_c = res_df["Correctness"].mean()
    mean_e = res_df["Evidence"].mean()

    print("\n" + "=" * 60)
    print("BENCHMARK SUMMARY")
    print("=" * 60)
    print(f"Model:            {model_name}")
    print(f"Mean Score:       {mean_score:.4f} / 1.0000")
    print(f"Mean Correctness: {mean_c:.4f} / 1.0000")
    print(f"Mean Evidence:    {mean_e:.4f} / 1.0000")
    print("\nBy Domain:")
    print(res_df.groupby("Domain")[["Correctness", "Evidence", "Score"]].mean())

    safe_name = model_name.replace(":", "_").replace("/", "_")
    log_path = PROJECT_ROOT / f"logs/train_benchmark_{safe_name}.csv"
    res_df.to_csv(log_path, index=False)
    print(f"\nDetailed log saved to {log_path}")
    return mean_score


if __name__ == "__main__":
    m = sys.argv[1] if len(sys.argv) > 1 else "qwen2.5:1.5b"
    run_train_benchmark(m)
