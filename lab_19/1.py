import tkinter as tk
from tkinter import ttk, messagebox
import math

def calculate():
    try:
        task = task_var.get()

        if task == "Квадрат по координатам (площадь и периметр)":
            x1 = float(entry1.get())
            y1 = float(entry2.get())
            x2 = float(entry3.get())
            y2 = float(entry4.get())
            side = math.dist((x1, y1), (x2, y2))
            area = side ** 2
            perimeter = 4 * side
            output = f"Сторона: {side:.2f}\nПлощадь: {area:.2f}\nПериметр: {perimeter:.2f}"

        elif task == "По площади квадрата (диагональ и круг)":
            S = float(entry1.get())
            a = math.sqrt(S)
            d = a * math.sqrt(2)
            S1 = math.pi * (d / 2) ** 2
            output = f"Сторона: {a:.2f}\nДиагональ: {d:.2f}\nПлощадь круга: {S1:.2f}"

        elif task == "Равнобедренный треугольник (основание и угол)":
            c = float(entry1.get())
            alpha = math.radians(float(entry2.get()))
            a = c / (2 * math.sin(alpha / 2))
            h = a * math.cos(alpha / 2)
            S = 0.5 * c * h
            output = f"Площадь: {S:.2f}\nБоковая сторона: {a:.2f}"

        elif task == "Прямоугольник в окружности":
            R = float(entry1.get())
            n = float(entry2.get())
            b = math.sqrt((2 * R) ** 2 / (n ** 2 + 1))
            a = n * b
            diag = 2 * R
            S = a * b
            output = f"Стороны: a = {a:.2f}, b = {b:.2f}\nДиагональ: {diag:.2f}\nПлощадь: {S:.2f}"

        else:
            output = "Выберите задачу."

        result.delete("1.0", tk.END)
        result.insert(tk.END, output)

    except Exception as e:
        messagebox.showerror("Ошибка", str(e))

def update_fields(event):
    for widget in input_frame.winfo_children():
        widget.destroy()

    task = task_var.get()

    if task == "Квадрат по координатам (площадь и периметр)":
        labels = ["x1", "y1", "x2", "y2"]
    elif task == "По площади квадрата (диагональ и круг)":
        labels = ["Площадь S"]
    elif task == "Равнобедренный треугольник (основание и угол)":
        labels = ["Основание c", "Угол α (в градусах)"]
    elif task == "Прямоугольник в окружности":
        labels = ["Радиус R", "Отношение сторон n"]
    else:
        labels = []

    global entry1, entry2, entry3, entry4
    entry1 = entry2 = entry3 = entry4 = tk.Entry(input_frame)

    entries = [entry1, entry2, entry3, entry4]
    for i, label in enumerate(labels):
        tk.Label(input_frame, text=label).grid(row=i, column=0, sticky="e")
        entries[i] = tk.Entry(input_frame)
        entries[i].grid(row=i, column=1)

        if i == 0: entry1 = entries[i]
        if i == 1: entry2 = entries[i]
        if i == 2: entry3 = entries[i]
        if i == 3: entry4 = entries[i]

# Основное окно
root = tk.Tk()
root.title("Геометрические задачи")

task_var = tk.StringVar()
task_list = [
    "Квадрат по координатам (площадь и периметр)",
    "По площади квадрата (диагональ и круг)",
    "Равнобедренный треугольник (основание и угол)",
    "Прямоугольник в окружности"
]

tk.Label(root, text="Выберите задачу:").pack()
task_menu = ttk.Combobox(root, textvariable=task_var, values=task_list, state="readonly")
task_menu.pack()
task_menu.bind("<<ComboboxSelected>>", update_fields)

input_frame = tk.Frame(root)
input_frame.pack(pady=10)

tk.Button(root, text="Вычислить", command=calculate).pack(pady=5)

result = tk.Text(root, height=6, width=50)
result.pack()

root.mainloop()
