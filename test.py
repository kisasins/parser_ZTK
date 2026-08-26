import re

# Открываем исходный файл для чтения
with open('input.txt', 'r', encoding='utf-8') as infile:
    lines = infile.readlines()

# Словарь для хранения получателей и количества их упоминаний
recipient_counts = {}

# Регулярное выражение для извлечения получателя
recipient_pattern = re.compile(r"Получатель:\s*'([^']+)'|Получатель:\s*\"([^\"]+)\"")

# Проходим по строкам и извлекаем получателей
for line in lines:
    match = recipient_pattern.search(line)
    if match:
        recipient = match.group(1) if match.group(1) else match.group(2)
        recipient = recipient.strip()
        
        # Увеличиваем счетчик для получателя
        if recipient in recipient_counts:
            recipient_counts[recipient] += 1
        else:
            recipient_counts[recipient] = 1

# Сортируем получателей по количеству упоминаний в порядке убывания
sorted_recipients = sorted(recipient_counts.items(), key=lambda x: x[1], reverse=True)

# Открываем новый файл для записи результатов
with open('output.txt', 'w', encoding='utf-8') as outfile:
    for recipient, count in sorted_recipients:
        outfile.write(f'Получатель: {recipient}, Количество упоминаний: {count}\n')

print('Скрипт успешно выполнен. Результаты записаны в output.txt')
