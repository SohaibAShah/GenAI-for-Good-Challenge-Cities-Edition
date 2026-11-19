import fitz

doc = fitz.open("sources/SRC_4007ccef1d66__burgos.pdf")
print("=== TABLE 3 in burgos.pdf ===")
text = doc[7].get_text() # Page 8
print(text)
text9 = doc[8].get_text() # Page 9
print("=== PAGE 9 ===")
print(text9[:1000])
