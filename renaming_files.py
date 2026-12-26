# Renaiming files 25/12/2026 🎄🎁🎅🤶

import os

path = "C:/Workarea/python/Renaming_files_images"
prefix = "imagen_"
extentions = (".jpeg", ".png", ".jpg")

files = []
print("Renaming files")

for f in os.listdir(path):
    if f.endswith(extentions):
        files.append(f)

for i, current_name in enumerate(files, start=1):
    current_extention = os.path.splitext(current_name)[1]
    new_name = f"{prefix}{i:03}{current_extention}"
    current_path = os.path.join(path, current_name)
    new_path = os.path.join(path, new_name)
    os.rename(current_path, new_path)
    