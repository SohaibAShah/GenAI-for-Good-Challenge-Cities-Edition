#!/usr/bin/env python3
import json
from pathlib import Path
from pypdf import PdfReader
import pandas as pd

root = Path('/home/syed/PhD/Zindigi_Cities/sources')
pdf_path = list(root.glob('*Kenya_Road_Safety_Report_Excerpt.pdf'))[0]

reader = PdfReader(pdf_path)
pages_text = {i+1: p.extract_text() or "" for i, p in enumerate(reader.pages)}

test_df = pd.read_csv('/home/syed/PhD/Zindigi_Cities/data/raw/Test.csv')
case1 = test_df[test_df['Case_ID'] == '3c661371-f250-4a62-b2b3-1ebefd43a573']

for idx, r in case1.iterrows():
    qid = r['ID']
    q = r['Question']
    print("=" * 80)
    print(f"Q: {q}")
    # Extract salient keywords from Question
    words = [w.lower().strip("?,.'\"") for w in q.split() if len(w) > 4 and w.lower() not in ["could", "about", "would", "which", "their", "these", "after", "before", "during", "report", "someone", "please"]]
    
    scored_pages = []
    for p_num, p_txt in pages_text.items():
        score = sum(1 for w in words if w in p_txt.lower())
        if score > 0:
            scored_pages.append((score, p_num))
    
    scored_pages.sort(key=lambda x: x[0], reverse=True)
    top_pages = [p for s, p in scored_pages[:2]]
    print(f"Top matching pages: {top_pages}")
    for p in top_pages:
        print(f"--- Page {p} excerpt ---")
        lines = [l for l in pages_text[p].split("\n") if any(w in l.lower() for w in words[:3])]
        print("\n".join(lines[:4]))
