from PIL import Image
im1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")
im2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")
print("Sheet 1 size:", im1.size)
print("Sheet 2 size:", im2.size)
