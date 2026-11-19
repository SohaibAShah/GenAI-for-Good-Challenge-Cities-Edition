#!/usr/bin/env python3
import urllib.request
import json
import time

prompt = """You are an expert factual question-answering assistant.
Answer the following question in 1 concise, direct sentence (under 200 characters).
Do not guess. Use the provided context.

Context:
The maximum Act_height is 89.0, recorded for tree codes 194608 and 205204.

Question:
What is the stored maximum Act_height and which Tree_code records attain it?

Answer:"""

req_data = json.dumps({
    "model": "qwen2.5:1.5b",
    "prompt": prompt,
    "stream": False,
    "options": {
        "temperature": 0.0,
        "num_predict": 64
    }
}).encode('utf-8')

req = urllib.request.Request(
    "http://127.0.0.1:11434/api/generate",
    data=req_data,
    headers={"Content-Type": "application/json"}
)

t0 = time.time()
with urllib.request.urlopen(req, timeout=30) as resp:
    res_bytes = resp.read()
t1 = time.time()

out = json.loads(res_bytes.decode('utf-8'))
print(f"Elapsed: {t1 - t0:.2f}s")
print("Response:", out.get("response", "").strip())
