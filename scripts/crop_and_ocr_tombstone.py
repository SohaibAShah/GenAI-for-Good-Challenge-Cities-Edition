from PIL import Image
from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img1 = Image.open("sources/SRC_78ae4e9d8616__tombstone-1.jpg")
img2 = Image.open("sources/SRC_cd7894632d0a__tombstone-2.jpg")

# 1. Arizona Brewery on Sheet 2 (around x=5442, y=590)
crop_brewery = img2.crop((4800, 300, 6000, 1500))
crop_brewery.save("scripts/tombstone_brewery.jpg")
res_brew, _ = engine("scripts/tombstone_brewery.jpg")
print("=== ARIZONA BREWERY CROP ===")
if res_brew:
    for item in res_brew:
        print(" ", item[1])

# 2. Fremont Street Pipes on Sheet 2 (around Fremont and 4th/5th)
crop_fremont = img2.crop((500, 2000, 4500, 4000))
crop_fremont.save("scripts/tombstone_fremont.jpg")
res_frem, _ = engine("scripts/tombstone_fremont.jpg")
print("\n=== FREMONT STREET PIPES CROP ===")
if res_frem:
    matches = [item[1] for item in res_frem if any(k in item[1].lower() for k in ["pipe", "inch", "\"", "water", "co", "huachuca", "fremont"])]
    for m in matches:
        print(" ", m)

# 3. Schieffelin Hall & Theatre on Sheet 1 (around x=5235, y=3702)
crop_theatre = img1.crop((4600, 3200, 5800, 4400))
crop_theatre.save("scripts/tombstone_theatre.jpg")
res_theatre, _ = engine("scripts/tombstone_theatre.jpg")
print("\n=== SCHIEFFELIN HALL & THEATRE CROP ===")
if res_theatre:
    for item in res_theatre:
        print(" ", item[1])

# 4. Block L / Fire Eng Ho on Sheet 1 (around City Hall x=4418, y=3402)
crop_block_l = img1.crop((3800, 2800, 4800, 4200))
crop_block_l.save("scripts/tombstone_block_l.jpg")
res_block_l, _ = engine("scripts/tombstone_block_l.jpg")
print("\n=== BLOCK L / FIRE ENG HO CROP ===")
if res_block_l:
    for item in res_block_l:
        print(" ", item[1])
