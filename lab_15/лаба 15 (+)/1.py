from collections import namedtuple

Anketa = namedtuple('Anketa', ['fio', 'birth', 'kurs'])

student = Anketa(fio="Иванов Иван Иванович", birth="01.01.2000", kurs=3)

print(f"Ф.И.О.: {student.fio}")
print(f"Дата рождения: {student.birth}")
print(f"Курс: {student.kurs}")