import fitz

doc = fitz.open("sources/SRC_f2859e17ab7b__accra.pdf")
print("Searching for 6.92...")

for page_num in range(len(doc)):
    text = doc[page_num].get_text()
    if "6.92" in text or "6,92" in text:
        print(f"=== PAGE {page_num + 1} ===")
        for line in text.split("\n"):
            if any(k in line for k in ["6.92", "women", "female", "gender", "odds", "probability", "adjusted", "unadjusted", "crude", "model"]):
                print(line)
        print("\nFull section:")
        start = max(0, text.find("6.92") - 300)
        end = min(len(text), text.find("6.92") + 400)
        print(text[start:end])
