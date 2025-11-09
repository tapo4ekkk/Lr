import tkinter as tk
from tkinter import messagebox, font
import math

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🧮 Калькулятор")
        self.geometry("360x660")
        self.configure(bg="#e6f2ff")
        self.resizable(False, False)

        self.expression = ""
        self.create_widgets()
        self.bind("<Tab>", self.focus_next_widget)

    def create_widgets(self):
        self.custom_font = font.Font(family="Segoe UI", size=18, weight="bold")

        # Поле вывода
        self.entry = tk.Entry(self, font=self.custom_font, justify="right", bd=10, relief=tk.FLAT, state="readonly", readonlybackground="white", fg="#333")
        self.entry.grid(row=0, column=0, columnspan=4, padx=15, pady=20, sticky="we")
        self.update_entry("0")

        btn_cfg = {
            "font": self.custom_font,
            "width": 4,
            "height": 2,
            "bd": 0,
            "bg": "#ffffff",
            "fg": "#333333",
            "activebackground": "#d6eaff"
        }

        # Кнопки без "="
        buttons = [
            ("<-", self.backspace), ("ce", self.clear_entry), ("C", self.clear_all), ("√", self.sqrt),
            ("7", lambda: self.add_char("7")), ("8", lambda: self.add_char("8")), ("9", lambda: self.add_char("9")), ("x²", self.square),
            ("4", lambda: self.add_char("4")), ("5", lambda: self.add_char("5")), ("6", lambda: self.add_char("6")), ("1/x", self.inverse),
            ("1", lambda: self.add_char("1")), ("2", lambda: self.add_char("2")), ("3", lambda: self.add_char("3")), ("-", lambda: self.add_char("-")),
            ("0", lambda: self.add_char("0")), (",", lambda: self.add_char(".")), ("*", lambda: self.add_char("*")), ("+", lambda: self.add_char("+")),
            ("/", lambda: self.add_char("/"))
        ]

        row = 1
        col = 0
        for text, command in buttons:
            btn = tk.Button(self, text=text, command=command, **btn_cfg)
            btn.grid(row=row, column=col, padx=5, pady=5)
            col += 1
            if col > 3:
                col = 0
                row += 1

        # Кнопка "="
        equal_btn = tk.Button(self, text="=", command=self.calculate, font=self.custom_font, bg="#4da6ff", fg="white", activebackground="#66b3ff", width=4, height=5)
        equal_btn.grid(row=5, column=3, rowspan=2, padx=5, pady=5)

    def update_entry(self, value):
        self.entry.configure(state="normal")
        self.entry.delete(0, tk.END)
        self.entry.insert(0, value)
        self.entry.configure(state="readonly")

    def add_char(self, char):
        if char == "." and (not self.expression or self.expression[-1] in ".*/+-"):
            return
        if self.expression == "0" and char not in ".*/+-":
            self.expression = char
        else:
            self.expression += char
        self.update_entry(self.expression)

    def clear_entry(self):
        self.expression = ""
        self.update_entry("0")

    def clear_all(self):
        self.expression = ""
        self.update_entry("0")

    def backspace(self):
        self.expression = self.expression[:-1]
        self.update_entry(self.expression if self.expression else "0")

    def sqrt(self):
        try:
            result = math.sqrt(float(self.expression))
            self.update_result(result)
        except Exception:
            self.show_error()

    def square(self):
        try:
            result = float(self.expression) ** 2
            self.update_result(result)
        except Exception:
            self.show_error()

    def inverse(self):
        try:
            result = 1 / float(self.expression)
            self.update_result(result)
        except Exception:
            self.show_error()

    def calculate(self):
        try:
            result = eval(self.expression)
            self.update_result(result)
        except Exception:
            self.show_error()

    def update_result(self, result):
        self.expression = str(round(result, 6))
        self.update_entry(self.expression)

    def show_error(self):
        self.expression = ""
        self.update_entry("Ошибка")
        messagebox.showerror("Ошибка", "Недопустимая операция или деление на ноль.")

    def focus_next_widget(self, event):
        event.widget.tk_focusNext().focus()
        return "break"

if __name__ == "__main__":
    calc = Calculator()
    calc.mainloop()
