from pypdf import PdfReader

reader = PdfReader("sources/SRC_caab194617f5__correction_climatique_definitions_v2_pdf.pdf")
for i, page in enumerate(reader.pages):
    print(f"Page {i+1} images: {len(page.images)}")
    for img in page.images:
        print(f"  img: {img.name}")
