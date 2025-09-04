import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import random
import string
import json
import base64
from cryptography.fernet import Fernet
import os
from datetime import datetime

class PasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Генератор паролей с хранилищем")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # Настройки генерации паролей
        self.password_length = tk.IntVar(value=12)
        self.include_uppercase = tk.BooleanVar(value=True)
        self.include_lowercase = tk.BooleanVar(value=True)
        self.include_numbers = tk.BooleanVar(value=True)
        self.include_symbols = tk.BooleanVar(value=True)
        self.exclude_similar = tk.BooleanVar(value=True)
        
        # Данные для хранения паролей
        self.stored_passwords = []
        self.encryption_key = None
        self.data_file = "passwords.json"
        
        self.load_encryption_key()
        self.load_stored_passwords()
        self.create_widgets()
        
    def load_encryption_key(self):
        """Загружает или создает ключ шифрования"""
        key_file = "encryption.key"
        if os.path.exists(key_file):
            with open(key_file, 'rb') as f:
                self.encryption_key = f.read()
        else:
            self.encryption_key = Fernet.generate_key()
            with open(key_file, 'wb') as f:
                f.write(self.encryption_key)
    
    def encrypt_password(self, password):
        """Шифрует пароль"""
        f = Fernet(self.encryption_key)
        return f.encrypt(password.encode()).decode()
    
    def decrypt_password(self, encrypted_password):
        """Расшифровывает пароль"""
        f = Fernet(self.encryption_key)
        return f.decrypt(encrypted_password.encode()).decode()
    
    def load_stored_passwords(self):
        """Загружает сохраненные пароли"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    self.stored_passwords = json.load(f)
            except:
                self.stored_passwords = []
    
    def save_stored_passwords(self):
        """Сохраняет пароли в файл"""
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.stored_passwords, f, ensure_ascii=False, indent=2)
    
    def create_widgets(self):
        """Создает интерфейс"""
        # Заголовок
        title_label = tk.Label(self.root, text="Генератор паролей с хранилищем", 
                              font=('Arial', 16, 'bold'), bg='#f0f0f0')
        title_label.pack(pady=10)
        
        # Создаем notebook для вкладок
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Вкладка генерации паролей
        self.generator_frame = ttk.Frame(notebook)
        notebook.add(self.generator_frame, text="Генератор")
        
        # Вкладка хранилища
        self.storage_frame = ttk.Frame(notebook)
        notebook.add(self.storage_frame, text="Хранилище")
        
        self.create_generator_tab()
        self.create_storage_tab()
    
    def create_generator_tab(self):
        """Создает вкладку генератора"""
        # Настройки длины пароля
        length_frame = ttk.LabelFrame(self.generator_frame, text="Длина пароля")
        length_frame.pack(fill='x', padx=10, pady=5)
        
        length_scale = ttk.Scale(length_frame, from_=4, to=50, 
                                variable=self.password_length, orient='horizontal')
        length_scale.pack(fill='x', padx=5, pady=5)
        
        length_label = tk.Label(length_frame, textvariable=self.password_length, 
                               font=('Arial', 12, 'bold'))
        length_label.pack()
        
        # Настройки символов
        chars_frame = ttk.LabelFrame(self.generator_frame, text="Используемые символы")
        chars_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Checkbutton(chars_frame, text="Заглавные буквы (A-Z)", 
                       variable=self.include_uppercase).pack(anchor='w', padx=5)
        ttk.Checkbutton(chars_frame, text="Строчные буквы (a-z)", 
                       variable=self.include_lowercase).pack(anchor='w', padx=5)
        ttk.Checkbutton(chars_frame, text="Цифры (0-9)", 
                       variable=self.include_numbers).pack(anchor='w', padx=5)
        ttk.Checkbutton(chars_frame, text="Символы (!@#$%^&*)", 
                       variable=self.include_symbols).pack(anchor='w', padx=5)
        ttk.Checkbutton(chars_frame, text="Исключить похожие символы (0O1lI)", 
                       variable=self.exclude_similar).pack(anchor='w', padx=5)
        
        # Кнопки генерации
        button_frame = ttk.Frame(self.generator_frame)
        button_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(button_frame, text="Сгенерировать пароль", 
                  command=self.generate_password).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Очистить", 
                  command=self.clear_password).pack(side='left', padx=5)
        
        # Поле для отображения пароля
        password_frame = ttk.LabelFrame(self.generator_frame, text="Сгенерированный пароль")
        password_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.password_text = scrolledtext.ScrolledText(password_frame, height=3, 
                                                      font=('Courier', 12))
        self.password_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Кнопки для работы с паролем
        password_buttons = ttk.Frame(password_frame)
        password_buttons.pack(fill='x', padx=5, pady=5)
        
        ttk.Button(password_buttons, text="Копировать", 
                  command=self.copy_password).pack(side='left', padx=5)
        ttk.Button(password_buttons, text="Сохранить в хранилище", 
                  command=self.save_password_dialog).pack(side='left', padx=5)
    
    def create_storage_tab(self):
        """Создает вкладку хранилища"""
        # Поиск
        search_frame = ttk.Frame(self.storage_frame)
        search_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(search_frame, text="Поиск:").pack(side='left')
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var)
        search_entry.pack(side='left', fill='x', expand=True, padx=5)
        search_entry.bind('<KeyRelease>', self.filter_passwords)
        
        # Кнопки управления
        buttons_frame = ttk.Frame(self.storage_frame)
        buttons_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(buttons_frame, text="Обновить", 
                  command=self.refresh_storage).pack(side='left', padx=5)
        ttk.Button(buttons_frame, text="Очистить все", 
                  command=self.clear_all_passwords).pack(side='left', padx=5)
        
        # Таблица с паролями
        columns = ('Название', 'Пароль', 'Дата создания')
        self.tree = ttk.Treeview(self.storage_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=200)
        
        self.tree.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Контекстное меню
        self.tree.bind('<Button-3>', self.show_context_menu)
        self.context_menu = tk.Menu(self.root, tearoff=0)
        self.context_menu.add_command(label="Копировать пароль", command=self.copy_selected_password)
        self.context_menu.add_command(label="Удалить", command=self.delete_selected_password)
        
        self.refresh_storage()
    
    def generate_password(self):
        """Генерирует пароль на основе настроек"""
        if not any([self.include_uppercase.get(), self.include_lowercase.get(), 
                   self.include_numbers.get(), self.include_symbols.get()]):
            messagebox.showerror("Ошибка", "Выберите хотя бы один тип символов!")
            return
        
        chars = ""
        if self.include_uppercase.get():
            chars += string.ascii_uppercase
        if self.include_lowercase.get():
            chars += string.ascii_lowercase
        if self.include_numbers.get():
            chars += string.digits
        if self.include_symbols.get():
            chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        if self.exclude_similar.get():
            chars = chars.replace('0', '').replace('O', '').replace('o', '')
            chars = chars.replace('1', '').replace('l', '').replace('I', '')
        
        password = ''.join(random.choice(chars) for _ in range(self.password_length.get()))
        
        self.password_text.delete(1.0, tk.END)
        self.password_text.insert(1.0, password)
    
    def clear_password(self):
        """Очищает поле пароля"""
        self.password_text.delete(1.0, tk.END)
    
    def copy_password(self):
        """Копирует пароль в буфер обмена"""
        password = self.password_text.get(1.0, tk.END).strip()
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo("Успех", "Пароль скопирован в буфер обмена!")
        else:
            messagebox.showwarning("Предупреждение", "Сначала сгенерируйте пароль!")
    
    def save_password_dialog(self):
        """Диалог сохранения пароля"""
        password = self.password_text.get(1.0, tk.END).strip()
        if not password:
            messagebox.showwarning("Предупреждение", "Сначала сгенерируйте пароль!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Сохранить пароль")
        dialog.geometry("300x150")
        dialog.transient(self.root)
        dialog.grab_set()
        
        tk.Label(dialog, text="Название:").pack(pady=5)
        name_entry = ttk.Entry(dialog, width=30)
        name_entry.pack(pady=5)
        name_entry.focus()
        
        def save_password():
            name = name_entry.get().strip()
            if not name:
                messagebox.showerror("Ошибка", "Введите название!")
                return
            
            encrypted_password = self.encrypt_password(password)
            password_data = {
                'name': name,
                'password': encrypted_password,
                'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            self.stored_passwords.append(password_data)
            self.save_stored_passwords()
            self.refresh_storage()
            dialog.destroy()
            messagebox.showinfo("Успех", "Пароль сохранен!")
        
        ttk.Button(dialog, text="Сохранить", command=save_password).pack(pady=10)
        ttk.Button(dialog, text="Отмена", command=dialog.destroy).pack()
    
    def refresh_storage(self):
        """Обновляет отображение хранилища"""
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for pwd_data in self.stored_passwords:
            decrypted_password = self.decrypt_password(pwd_data['password'])
            self.tree.insert('', 'end', values=(
                pwd_data['name'],
                decrypted_password,
                pwd_data['date']
            ))
    
    def filter_passwords(self, event=None):
        """Фильтрует пароли по поисковому запросу"""
        search_term = self.search_var.get().lower()
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for pwd_data in self.stored_passwords:
            if search_term in pwd_data['name'].lower():
                decrypted_password = self.decrypt_password(pwd_data['password'])
                self.tree.insert('', 'end', values=(
                    pwd_data['name'],
                    decrypted_password,
                    pwd_data['date']
                ))
    
    def show_context_menu(self, event):
        """Показывает контекстное меню"""
        item = self.tree.selection()[0] if self.tree.selection() else None
        if item:
            self.context_menu.post(event.x_root, event.y_root)
    
    def copy_selected_password(self):
        """Копирует выбранный пароль"""
        selection = self.tree.selection()
        if selection:
            item = self.tree.item(selection[0])
            password = item['values'][1]
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo("Успех", "Пароль скопирован!")
    
    def delete_selected_password(self):
        """Удаляет выбранный пароль"""
        selection = self.tree.selection()
        if selection:
            if messagebox.askyesno("Подтверждение", "Удалить выбранный пароль?"):
                item = self.tree.item(selection[0])
                name = item['values'][0]
                
                # Находим и удаляем из списка
                for i, pwd_data in enumerate(self.stored_passwords):
                    if pwd_data['name'] == name:
                        del self.stored_passwords[i]
                        break
                
                self.save_stored_passwords()
                self.refresh_storage()
                messagebox.showinfo("Успех", "Пароль удален!")
    
    def clear_all_passwords(self):
        """Очищает все сохраненные пароли"""
        if messagebox.askyesno("Подтверждение", "Удалить ВСЕ сохраненные пароли?"):
            self.stored_passwords = []
            self.save_stored_passwords()
            self.refresh_storage()
            messagebox.showinfo("Успех", "Все пароли удалены!")

def main():
    root = tk.Tk()
    app = PasswordGenerator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
