import re

# Открываем исходный файл для чтения
with open('inputperevoz.txt', 'r', encoding='utf-8') as infile:
    lines = infile.readlines()

# Множество для хранения уникальных строк
unique_lines = set()

# Регулярное выражение для извлечения строк, содержащих LT, PL или LV
line_pattern = re.compile(r'\b[A-ZА-Я0-9-]*?LT\b|\b[A-ZА-Я0-9-]*?PL\b|\b[A-ZА-Я0-9-]*?LV\b')

# Проходим по строкам и извлекаем строки, содержащие LT, PL или LV
for line in lines:
    if line_pattern.search(line):
        print(f"Found match in line: {line.strip()}")
        unique_lines.add(line.strip())
    else:
        print(f"No match found in line: {line.strip()}")

# Открываем новый файл для записи результатов
with open('output_vehicles.txt', 'w', encoding='utf-8') as outfile:
    for unique_line in sorted(unique_lines):
        outfile.write(f'{unique_line}\n')

print('Скрипт успешно выполнен. Результаты записаны в output_vehicles.txt')
