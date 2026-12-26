# Renaiming files 25/12/2026 🎄🎁🎅🤶

import os

path = "C:/Workarea/python/Renaming_files_images"
prefix = "imagen_"
extentions = (".jpeg", ".png", ".jpg")

files = []
print("Renaming files and reverting renaming")

for f in os.listdir(path):
    if f.endswith(extentions):
        files.append(f)

# Creation of reverting logic
path_undo_file = os.path.join(path, "undo.bat")

with open(path_undo_file, "w", encoding="utf-8") as undo:
    for i, current_name in enumerate(files, start=1):
        current_extention = os.path.splitext(current_name)[1]
        new_name = f"{prefix}{i:03}{current_extention}"
        current_path = os.path.join(path, current_name)
        new_path = os.path.join(path, new_name)
        os.rename(current_path, new_path)
        undo.write(f'rename "{new_name}" "{current_name}" \n  ')
    undo.write("del \"%~f0\" ")


print(f"Renaming complete. Run \".bat\" to revert renaming on {path_undo_file}")