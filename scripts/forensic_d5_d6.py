from pathlib import Path
import re

d5_path = Path("submissions/sub_day5_high_precision.md")
d6_path = Path("submissions/sub_day6_high_precision.md")

d5_bytes = d5_path.read_bytes()
d6_bytes = d6_path.read_bytes()

print("D5 CRLF count:", d5_bytes.count(b"\r\n"))
print("D6 CRLF count:", d6_bytes.count(b"\r\n"))
print("D5 CR alone count:", d5_bytes.count(b"\r") - d5_bytes.count(b"\r\n"))
print("D6 CR alone count:", d6_bytes.count(b"\r") - d6_bytes.count(b"\r\n"))

d5_text = d5_bytes.decode("utf-8")
d6_text = d6_bytes.decode("utf-8")

# Check first 5 lines
print("\nD5 first 3 lines:\n", repr(d5_text[:100]))
print("\nD6 first 3 lines:\n", repr(d6_text[:100]))

# Check last 5 lines
print("\nD5 last 3 lines:\n", repr(d5_text[-100:]))
print("\nD6 last 3 lines:\n", repr(d6_text[-100:]))

pattern = re.compile(r"^##\s+([a-f0-9\-]+)\n\n(.*?)\n\n### Evidence\n(.*?)(?=\n## |\Z)", re.DOTALL | re.MULTILINE)
d5_secs = {m.group(1).strip(): (m.group(2).strip(), m.group(3).strip()) for m in pattern.finditer(d5_text)}
d6_secs = {m.group(1).strip(): (m.group(2).strip(), m.group(3).strip()) for m in pattern.finditer(d6_text)}

# Check max answer length
d5_ans_lens = [len(ans) for ans, ev in d5_secs.values()]
d6_ans_lens = [len(ans) for ans, ev in d6_secs.values()]
print(f"\nD5 answer lengths: min={min(d5_ans_lens)}, max={max(d5_ans_lens)}, avg={sum(d5_ans_lens)/len(d5_ans_lens):.1f}")
print(f"D6 answer lengths: min={min(d6_ans_lens)}, max={max(d6_ans_lens)}, avg={sum(d6_ans_lens)/len(d6_ans_lens):.1f}")

# Longest answers in D6
long_d6 = sorted([(len(ans), qid, ans) for qid, (ans, ev) in d6_secs.items()], reverse=True)
print("\nTop 5 longest answers in D6:")
for l, qid, ans in long_d6[:5]:
    print(f"  [{l} chars] {qid}: {ans[:120]}...")

# Check double quotes in D6
d5_quotes = d5_text.count('"')
d6_quotes = d6_text.count('"')
print(f"\nDouble quotes count: D5={d5_quotes}, D6={d6_quotes}")

# Check single quotes / apostrophes in D6
print(f"Single quotes count: D5={d5_text.count('\'')}, D6={d6_text.count('\'')}")
print(f"Backticks count: D5={d5_text.count('`')}, D6={d6_text.count('`')}")

# Check pipe symbols in evidence vs answers
for qid, (ans, ev) in d6_secs.items():
    if "|" in ans:
        print(f"WARNING: QID {qid} has '|' inside answer text!")

# Check if any evidence line has quotes or weird chars
for qid, (ans, ev) in d6_secs.items():
    for l in ev.splitlines():
        if l.count("|") != 2:
            print(f"WARNING: QID {qid} evidence line pipe count != 2: {l}")
