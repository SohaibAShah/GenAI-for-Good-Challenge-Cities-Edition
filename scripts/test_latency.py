#!/usr/bin/env python3
import time, json, urllib.request

def call():
    payload = {
        'model': 'qwen2.5:1.5b',
        'messages': [{'role': 'user', 'content': 'Is 5 greater than 3? Answer yes or no.'}],
        'stream': False,
        'keep_alive': '10m',
        'options': {'temperature': 0, 'num_predict': 30}
    }
    t0 = time.time()
    req = urllib.request.Request('http://127.0.0.1:11434/api/chat', data=json.dumps(payload).encode('utf-8'))
    with urllib.request.urlopen(req) as resp:
        res = json.load(resp)
    print(f"Done in {time.time()-t0:.3f}s: {res['message']['content'].strip()}")

call()
call()
call()
