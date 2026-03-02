import pathlib

file_path = pathlib.Path("data") / "notes.txt"

user_note = input("Введите вашу заметку: ")

with open(file_path, "a", encoding="utf-8") as file:
    file.write("\n" + user_note)

print("Заметка успешно добавлена в дневник!")