def get_year_suffix(age):
    if 11 <= age % 100 <= 14:
        return "лет"
    last_digit = age % 10
    if last_digit == 1:
        return "год"
    elif 2 <= last_digit <= 4:
        return "года"
    else:
        return "лет"

# Ввод числа лет
age = int(input("Введите количество лет: "))

# Вывод результата
print(f"{age} {get_year_suffix(age)}")
