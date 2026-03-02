import pathlib


folder = pathlib.Path("data")

folder.mkdir(parents=True, exist_ok=True)

file_path = folder / "notes.txt"
reversed_file_path = folder / "notes_reversed.txt"

with open(file_path, 'w', encoding="utf-8") as f:
    f.write("Python — крутой язык.\nЯ учу Playwright.")

with open(file_path, 'r', encoding="utf-8") as f:
    lines = f.readlines()

with open(reversed_file_path, 'w', encoding="utf-8") as f:
    f.writelines(lines[::-1])

print(f"Все файлы успешно созданы в папке: {folder.absolute()}")