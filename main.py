import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os
from datetime import datetime

class TaskGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")
        self.root.geometry("450x550")
        self.root.minsize(400, 500)

        self.history_file = "tasks_history.json"
        self.tasks = [
            {"text": "Прочитать статью", "category": "Учёба"},
            {"text": "Сделать зарядку", "category": "Спорт"},
            {"text": "Написать отчёт", "category": "Работа"},
            {"text": "Решить задачи по математике", "category": "Учёба"},
            {"text": "Сходить на пробежку", "category": "Спорт"},
            {"text": "Ответить на рабочие письма", "category": "Работа"},
            {"text": "Изучить новый алгоритм", "category": "Учёба"},
            {"text": "Сделать растяжку", "category": "Спорт"},
            {"text": "Подготовить презентацию", "category": "Работа"}
        ]

        self.history = self.load_history()
        self.setup_ui()
        self.update_history_display()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def setup_ui(self):
        # Фильтр
        ttk.Label(self.root, text="Фильтр по категории:").pack(pady=(10, 5))
        self.category_var = tk.StringVar(value="Все")
        self.categories = ["Все", "Учёба", "Спорт", "Работа"]
        self.category_menu = ttk.Combobox(self.root, textvariable=self.category_var, 
                                          values=self.categories, state="readonly")
        self.category_menu.pack(pady=5)
        self.category_menu.bind("<<ComboboxSelected>>", lambda e: self.update_history_display())

        # Кнопка генерации
        self.gen_btn = ttk.Button(self.root, text="🎲 Сгенерировать задачу", command=self.generate_task)
        self.gen_btn.pack(pady=10, fill=tk.X, padx=40)

        # Список истории
        ttk.Label(self.root, text="📜 История задач:").pack(pady=(10, 5))
        self.history_list = tk.Listbox(self.root, height=10, font=("Segoe UI", 10))
        self.history_list.pack(padx=20, fill=tk.BOTH, expand=True)

        # Добавление новой задачи
        ttk.Label(self.root, text="➕ Добавить новую задачу:").pack(pady=(10, 5))
        frame = ttk.Frame(self.root)
        frame.pack(fill=tk.X, padx=20)

        self.new_task_entry = ttk.Entry(frame)
        self.new_task_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.new_cat_var = tk.StringVar(value="Учёба")
        self.new_cat_menu = ttk.Combobox(frame, textvariable=self.new_cat_var, 
                                         values=["Учёба", "Спорт", "Работа"], state="readonly", width=10)
        self.new_cat_menu.pack(side=tk.RIGHT, padx=(5, 0))

        self.add_btn = ttk.Button(self.root, text="Добавить в список", command=self.add_new_task)
        self.add_btn.pack(pady=5, fill=tk.X, padx=40)

        # Кнопка сохранения
        self.save_btn = ttk.Button(self.root, text="💾 Сохранить историю", command=lambda: self.save_history())
        self.save_btn.pack(pady=5)

    def get_filtered_tasks(self):
        cat = self.category_var.get()
        return self.tasks if cat == "Все" else [t for t in self.tasks if t["category"] == cat]

    def generate_task(self):
        available = self.get_filtered_tasks()
        if not available:
            messagebox.showwarning("Внимание", "В выбранной категории нет задач!")
            return

        task = random.choice(available)
        record = {
            "text": task["text"],
            "category": task["category"],
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.history.append(record)
        self.update_history_display()
        self.save_history(silent=True)  # Автосохранение при генерации

    def add_new_task(self):
        text = self.new_task_entry.get().strip()
        if not text:
            messagebox.showerror("Ошибка ввода", "Поле задачи не может быть пустым!")
            return
        category = self.new_cat_var.get()
        self.tasks.append({"text": text, "category": category})
        self.new_task_entry.delete(0, tk.END)
        messagebox.showinfo("Успех", f"Задача '{text}' добавлена в категорию '{category}'")
        self.update_history_display()

    def update_history_display(self):
        self.history_list.delete(0, tk.END)
        cat_filter = self.category_var.get()
        for item in reversed(self.history):  # Новые задачи сверху
            if cat_filter == "Все" or item["category"] == cat_filter:
                self.history_list.insert(tk.END, f"[{item['category']}] {item['text']} ({item['timestamp']})")

    def save_history(self, silent=False):
        try:
            with open(self.history_file, "w", encoding="utf-8") as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
            if not silent:
                messagebox.showinfo("Сохранено", "История успешно сохранена в tasks_history.json")
        except Exception as e:
            if not silent:
                messagebox.showerror("Ошибка сохранения", str(e))

    def load_history(self):
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, Exception):
                return []
        return []

    def on_close(self):
        self.save_history(silent=True)
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskGeneratorApp(root)
    root.mainloop()