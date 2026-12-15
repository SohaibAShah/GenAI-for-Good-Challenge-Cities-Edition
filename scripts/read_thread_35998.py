import json
from pathlib import Path

p = Path("/mnt/c/Users/ASUS/.gemini/antigravity/brain/b3eb3b00-8bf3-459a-9c3e-dc0776e8b306/browser_sandbox/outputs/step_23.json")
if p.exists():
    data = json.loads(p.read_text(encoding="utf-8"))
    val = data.get("value", {})
    text = val.get("bodyText", "")
    print("Full thread 35998 text:")
    print(text)
else:
    print("File not found")
