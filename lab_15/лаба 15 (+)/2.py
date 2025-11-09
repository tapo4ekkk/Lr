from collections import namedtuple

# Создаем новый тип данных 'Anketa'
Anketa = namedtuple('Anketa', ['fio', 'birth', 'kurs'])

# Создаем список студентов
students = [
    Anketa(fio="Иванов Иван Иванович", birth="01.01.2000", kurs=3),
    Anketa(fio="Петров Петр Петрович", birth="12.12.1999", kurs=4),
    Anketa(fio="Сидоров Сидор Сидорович", birth="23.05.2001", kurs=2)
]

# Выводим значения полей на экран в удобочитаемом виде
for student in students:
    print("-" * 30)
    print(f"Ф.И.О.: {student.fio}")
    print(f"Дата рождения: {student.birth}")
    print(f"Курс: {student.kurs}")
print("-" * 30)