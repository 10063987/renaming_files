# Renaiming files 25/12/2026 🎄🎁🎅🤶

import os

import tkinter as tk
from tkinter import filedialog, messagebox

def folder_selection():
    path = filedialog.askdirectory(title="Browse folder")
    entry_folder.insert(0, path)

def files_renaming():
    path = entry_folder.get()
    prefix = prefix_entry.get()
    extentions = tuple(ext_entry.get().split(","))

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


    # print(f"Renaming complete. Run \".bat\" to revert renaming on {path_undo_file}")
    messagebox.showinfo("Success!", f"Renaming complete. Revert renaming executin .bat file {path_undo_file}")




# ---------------------------------------- GRAPHIC INTERPHACE ----------------------------------------


window = tk.Tk()
window.title("Renaming files")
window.geometry("400x260")
window.resizable(False, False)

tk.Label(window, text = "working directory: ").pack(pady=5)
frame_folder = tk.Frame(window)
frame_folder.pack()
entry_folder = tk.Entry(frame_folder, width=40)
entry_folder.pack(side=tk.LEFT, padx=5)
tk.Button(frame_folder, text="Browse", command=folder_selection).pack(side=tk.LEFT)

tk.Label(window, text="Prefix").pack(pady=5)
prefix_entry=tk.Entry(window, width=30)
prefix_entry.insert(0,"Imagen_")
prefix_entry.pack()


tk.Label(window, text="Extentions").pack(pady=5)
ext_entry=tk.Entry(window, width=30)
ext_entry.insert(0,".jpg,.png")
ext_entry.pack()

tk.Button(window, text="Rename files", command=files_renaming, bg="#04ba04", fg="#fff", padx=10).pack(pady=15)
window.mainloop()