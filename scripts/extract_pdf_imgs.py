from pypdf import PdfReader

reader = PdfReader("sources/SRC_caab194617f5__correction_climatique_definitions_v2_pdf.pdf")
for i, page in enumerate(reader.pages):
    print(f"Page {i+1} has {len(page.images)} images")
    for img in page.images:
        print(f"  {img.name}: size {img.image.size}, mode {img.image.mode}")
