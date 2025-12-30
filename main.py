import tkinter as tk
from tkinter import messagebox

def calculate_bmi():
    try:
        if not entry_weight.get() or not entry_height.get():
            raise ValueError("Поля не должны быть пустыми")

        weight = float(entry_weight.get())
        height = float(entry_height.get())

        if weight <= 0 or height <= 0:
            raise ValueError("Значения должны быть положительными")

        if weight > 500:
            raise ValueError("Слишком большая масса тела")

        if height > 3:
            raise ValueError("Слишком большой рост")

        bmi = weight / (height ** 2)
        bmi = round(bmi, 2)

        if bmi < 18.5:
            category = "Недостаточная масса"
        elif bmi < 25:
            category = "Норма"
        elif bmi < 30:
            category = "Избыточная масса"
        else:
            category = "Ожирение"

        result_label.config(text=f"ИМТ: {bmi}\n{category}")

    except ValueError as e:
        messagebox.showerror("Ошибка ввода", str(e))

    except ZeroDivisionError:
        messagebox.showerror("Ошибка", "Рост не может быть равен нулю")

    except Exception:
        messagebox.showerror("Ошибка", "Произошла непредвиденная ошибка")

window = tk.Tk()
window.title("Калькулятор индекса массы тела")
window.geometry("320x260")
window.resizable(False, False)

tk.Label(window, text="Масса тела (кг):").pack(pady=5)
entry_weight = tk.Entry(window)
entry_weight.pack()

tk.Label(window, text="Рост (м):").pack(pady=5)
entry_height = tk.Entry(window)
entry_height.pack()

tk.Button(
    window,
    text="Рассчитать ИМТ",
    command=calculate_bmi
).pack(pady=15)

result_label = tk.Label(window, text="", font=("Arial", 10))
result_label.pack(pady=10)

window.mainloop()
