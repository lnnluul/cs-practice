from pathlib import Path # импортирую класс
from tablestats import read_rows, count_types, total_minutes, to_csv # импортирую функции
folder = Path(__file__).parent # определяет папку в которой лежит скрипт
filename = input().strip() # считывает имя файла 
with open(folder / filename, encoding="utf-8") as table: # открываю исходную таблицу на чтение 

    rows = read_rows(table)
counts = count_types(rows)
print(len(rows))
print(len(counts))
print(total_minutes(rows, "ошибка"))
with open(folder / "summary.csv", "w", encoding="utf-8") as out:
    out.write(to_csv(counts))