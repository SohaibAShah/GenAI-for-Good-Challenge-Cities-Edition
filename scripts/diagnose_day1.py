#!/usr/bin/env python3
import pandas as pd
from pathlib import Path

df = pd.read_csv('/home/syed/PhD/Zindigi_Cities/logs/train_benchmark_qwen2.5_1.5b.csv')
for i, r in df.iterrows():
    print(f"=== Q{i+1}: ID {r['ID']} ({r['Domain']}) | Score: {r['Score']} | C={r['Correctness']} E={r['Evidence']} ===")
    print(f"  PRED ANS: {r['Pred_Answer']}")
    print(f"  GOLD ANS: {r['Gold_Answer']}")
    print(f"  PRED EV : {r['Pred_Evidence']}")
    print()
