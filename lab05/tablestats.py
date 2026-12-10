def read_rows(lines):
    rows = [] # список записей
    header = None # переменная для хранения заголовков
    for line in lines:
        line = line.strip()
        if not line:
            continue
        values = [value.strip() for value in line.split(",")]
        # делю строку по запятой

        if header is None:
            header = values
            continue
# пропускаем если строка битая
        if len(values) != len(header):
            continue
        row = dict(zip(header, values)) # соединяю заготовки и значения
        rows.append(row) # готовую запись в общий список
    return rows

def count_types(rows):
    counts = {}
    for row in rows:
        kind = row["тип"] # достаю тип события из текущей строки
        if kind not in counts:
            counts[kind] = 0
        counts[kind] += 1
    return counts

def total_minutes(rows, kind):
    total = 0.0 # накопитель суммы минут
    for row in rows:
        if row["тип"] == kind:
            try:
                minutes = float(row["минуты"].replace(",", "."))
                total += minutes
            except ValueError: # пропускаю, если в ячейке не число                 
                continue
    return round(total, 1) # округляю итоговую сумму до десятых


def to_csv(counts):
    result = "тип,количество\n" # формирую текст с заголовка
    for kind in sorted(counts): # возвращает список ключей словаря
        result += f"{kind},{counts[kind]}\n" # дописываю строку и перенос на новую
    return result