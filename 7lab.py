import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText
from itertools import combinations
import timeit

# Исходный массив: числа от 1 до 15
ARR = list(range(1, 16))

# Находим индексы положительных элементов на четных местах (1-based)
def get_even_positions(a):
    return [i for i in range(len(a)) if (i + 1) % 2 == 0 and a[i] > 0]

# Оптимизированная генерация: ровно p обнулений и min_sum ограничение
def gen_optimized_with_min_sum(a, positions, p, min_sum):
    results = []
    for combo in combinations(positions, p):
        b = a.copy()
        for pos in combo:
            b[pos] = 0
        if sum(b) >= min_sum:
            results.append(b)
    return results

# Обработчик кнопки "Запустить"
def on_run():
    try:
        p = int(entry_p.get())
        min_sum = int(entry_min_sum.get())
    except ValueError:
        text_output.delete(1.0, tk.END)
        text_output.insert(tk.END, "Ошибка: введите целые числа для p и min_sum.\n")
        return

    positions = get_even_positions(ARR)
    # Засекаем время генерации
    timer = timeit.Timer(lambda: gen_optimized_with_min_sum(ARR, positions, p, min_sum))
    t_opt = timer.timeit(number=1)

    res_opt = gen_optimized_with_min_sum(ARR, positions, p, min_sum)
    total_opt = len(res_opt)

    # Формируем вывод
    text_output.delete(1.0, tk.END)
    text_output.insert(tk.END, f"Параметры: p={p}, min_sum={min_sum}\n")
    text_output.insert(tk.END, f"Всего подходящих вариантов: {total_opt}\n\n")

    text_output.insert(tk.END, "Первые 5 оптимизированных вариантов:\n")
    for variant in res_opt[:5]:
        text_output.insert(tk.END, f"{variant}\n")
    text_output.insert(tk.END, "\n")

    if res_opt:
        best = max(res_opt, key=sum)
        text_output.insert(tk.END, f"Лучший вариант (макс. сумма {sum(best)}): {best}\n\n")

    text_output.insert(tk.END, f"Время выполнения: {t_opt:.6f} сек\n")

# Создание графического интерфейса
root = tk.Tk()
root.title("Оптимизированная генерация вариантов — Вариант 20, ЛР №6")

frm = ttk.Frame(root, padding=10)
frm.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

# Метки и поля ввода
ttk.Label(frm, text="Ровно p обнулений:").grid(row=0, column=0, sticky=tk.W)
entry_p = ttk.Entry(frm, width=5)
entry_p.grid(row=0, column=1, sticky=tk.W)
entry_p.insert(0, "3")

ttk.Label(frm, text="Минимальная сумма:").grid(row=1, column=0, sticky=tk.W)
entry_min_sum = ttk.Entry(frm, width=5)
entry_min_sum.grid(row=1, column=1, sticky=tk.W)
entry_min_sum.insert(0, "75")

# Кнопка запуска
btn_run = ttk.Button(frm, text="Запустить", command=on_run)
btn_run.grid(row=2, column=0, columnspan=2, pady=5)

# Поле вывода результатов
text_output = ScrolledText(frm, width=60, height=20)
text_output.grid(row=3, column=0, columnspan=2, pady=5)

# Расширяем окно вместе с фреймом
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
frm.columnconfigure(1, weight=1)

root.mainloop()
