# Открываем файл и читаем данные
with open("numbers.txt", "r") as file:
    numbers = list(map(int, file.read().split()))

# Выводим весь список
print("Полный список:", numbers)

# Выводим только четные элементы
even_numbers = [num for num in numbers if num % 2 == 0]
print("Четные элементы:", even_numbers)