import tkinter as tk
from tkinter import messagebox


def calculate():
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        h = float(entry_h.get())
        if h <= 0:
            raise ValueError("Шаг должен быть положительным числом.")
        if a > b:
            raise ValueError("Значение a должно быть меньше или равно b.")

        result_text = ""
        x = a
        while x <= b:
            y = x ** 2
            result_text += f"x = {x:.2f}, y = {y:.2f}\n"
            x += h

        result.delete("1.0", tk.END)
        result.insert(tk.END, result_text)
    except ValueError as e:
        messagebox.showerror("Ошибка ввода", str(e))


# Создание формы
root = tk.Tk()
root.title("Вычисление функции y = x^2")

tk.Label(root, text="Введите a:").grid(row=0, column=0)
entry_a = tk.Entry(root)
entry_a.grid(row=0, column=1)

tk.Label(root, text="Введите b:").grid(row=1, column=0)
entry_b = tk.Entry(root)
entry_b.grid(row=1, column=1)

tk.Label(root, text="Введите h:").grid(row=2, column=0)
entry_h = tk.Entry(root)
entry_h.grid(row=2, column=1)

tk.Button(root, text="Вычислить", command=calculate).grid(row=3, column=0, columnspan=2, pady=5)

result = tk.Text(root, height=10, width=40)
result.grid(row=4, column=0, columnspan=2)

root.mainloop()
