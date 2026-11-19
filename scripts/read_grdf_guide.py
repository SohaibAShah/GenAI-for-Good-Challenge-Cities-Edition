import json

print("--- SourceGuide.txt ---")
try:
    with open("sources/SRC_dc100a94ccc0__SourceGuide.txt", "r", encoding="utf-8") as f:
        print(f.read()[:1000])
except Exception as e:
    print(e)

print("\n--- DatasetMetadata.json ---")
try:
    with open("sources/SRC_059cdbb8cd36__DatasetMetadata.json", "r", encoding="utf-8") as f:
        print(f.read()[:1000])
except Exception as e:
    print(e)
