def power(base, exponent):  # Декомпозиция (функция отдельно от вызова)
    if exponent == 0:  # База рекурсии (условие остановки)
        return 1
    return base * power(base, exponent - 1)  # Рекурсивный шаг (уменьшаем exponent)

result = power(2, 3)  # Параметризация (можно передавать разные base и exponent)
print(result)  # Вывод результата
