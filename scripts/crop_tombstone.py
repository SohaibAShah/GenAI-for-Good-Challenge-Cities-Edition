from PIL import Image

img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")
print("Tombstone-1 dimensions:", img1.size)

img2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")
print("Tombstone-2 dimensions:", img2.size)

w, h = img1.size
crop_notes = img1.crop((0, 0, int(w * 0.4), int(h * 0.5)))
crop_notes.save("scripts/tombstone1_notes.jpg")
print("Saved tombstone1_notes.jpg")
