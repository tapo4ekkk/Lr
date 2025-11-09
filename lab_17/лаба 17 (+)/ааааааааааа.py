# Открываем исходный файл для чтения
with open('input.txt', 'r') as infile:
    numbers = infile.readlines()  # Читаем все строки в список

# Переворачиваем порядок чисел
numbers = numbers[::-1]

# Открываем целевой файл для записи
with open('output.txt', 'w') as outfile:
    outfile.writelines(numbers)  # Записываем строки в файл