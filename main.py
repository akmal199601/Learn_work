import os
import pathlib

pathlib

with open("notes.txt",'w',encoding="utf-8") as f:
    f.write("Python — крутой язык.\nЯ учу Playwright.")

with open("notes.txt",'r',encoding="utf-8") as f:
    lines = f.readlines()

with open("notes.txt",'w',encoding="utf-8") as f:
    f.writelines(lines[::1])
print(len("Check file notes.txt"))
