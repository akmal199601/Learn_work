import pathlib

folder = pathlib.Path("data")

folder.mkdir(parents=True, exist_ok=True)
hello = folder / "hello.txt"

with open(hello, "w", encoding="utf-8") as file:
    file.write("Привет, мир!")
print(f"Файл создан и добавлен {hello}")

