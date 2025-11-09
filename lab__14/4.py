def greet(counter, total_steps):  # Декомпозиция (функция отдельно от вызова)
    if counter > total_steps:  # База рекурсии (условие остановки)
        return
    print(f"Привет, {counter}")  # Вывод текущего шага
    greet(counter + 1, total_steps)  # Рекурсивный шаг (увеличиваем counter)

greet(1, 5)  # Параметризация (можно передавать разные counter и total_steps)
