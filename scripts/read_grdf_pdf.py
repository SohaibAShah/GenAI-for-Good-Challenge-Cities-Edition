from pypdf import PdfReader

reader = PdfReader("sources/SRC_caab194617f5__correction_climatique_definitions_v2_pdf.pdf")
print(f"Total pages: {len(reader.pages)}")
for idx, page in enumerate(reader.pages):
    text = page.extract_text() or ""
    print(f"\n--- Page {idx+1} ---")
    lines = text.split('\n')
    for line in lines[:25]:
        print(line)
