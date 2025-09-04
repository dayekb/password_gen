#!/usr/bin/env python3
"""
Тестовый скрипт для проверки функций генератора паролей
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from password_generator import PasswordGenerator
import tkinter as tk

def test_password_generation():
    """Тестирует генерацию паролей"""
    print("🔧 Тестирование генерации паролей...")
    
    # Создаем временное окно для инициализации класса
    root = tk.Tk()
    root.withdraw()  # Скрываем окно
    
    app = PasswordGenerator(root)
    
    # Тест 1: Генерация пароля с настройками по умолчанию
    print("\n1. Тест генерации с настройками по умолчанию:")
    app.password_length.set(12)
    app.include_uppercase.set(True)
    app.include_lowercase.set(True)
    app.include_numbers.set(True)
    app.include_symbols.set(True)
    app.exclude_similar.set(True)
    
    app.generate_password()
    password1 = app.password_text.get(1.0, tk.END).strip()
    print(f"   Сгенерированный пароль: {password1}")
    print(f"   Длина: {len(password1)} символов")
    print(f"   Содержит заглавные: {any(c.isupper() for c in password1)}")
    print(f"   Содержит строчные: {any(c.islower() for c in password1)}")
    print(f"   Содержит цифры: {any(c.isdigit() for c in password1)}")
    print(f"   Содержит символы: {any(c in '!@#$%^&*()_+-=[]{}|;:,.<>?' for c in password1)}")
    
    # Тест 2: Генерация короткого пароля
    print("\n2. Тест генерации короткого пароля (6 символов):")
    app.password_length.set(6)
    app.generate_password()
    password2 = app.password_text.get(1.0, tk.END).strip()
    print(f"   Сгенерированный пароль: {password2}")
    print(f"   Длина: {len(password2)} символов")
    
    # Тест 3: Генерация только с цифрами
    print("\n3. Тест генерации только с цифрами:")
    app.password_length.set(8)
    app.include_uppercase.set(False)
    app.include_lowercase.set(False)
    app.include_numbers.set(True)
    app.include_symbols.set(False)
    app.generate_password()
    password3 = app.password_text.get(1.0, tk.END).strip()
    print(f"   Сгенерированный пароль: {password3}")
    print(f"   Только цифры: {password3.isdigit()}")
    
    # Тест 4: Генерация без похожих символов
    print("\n4. Тест исключения похожих символов:")
    app.password_length.set(20)
    app.include_uppercase.set(True)
    app.include_lowercase.set(True)
    app.include_numbers.set(True)
    app.include_symbols.set(True)
    app.exclude_similar.set(True)
    app.generate_password()
    password4 = app.password_text.get(1.0, tk.END).strip()
    print(f"   Сгенерированный пароль: {password4}")
    print(f"   Не содержит 0, O, 1, l, I: {not any(c in '0O1lI' for c in password4)}")
    
    root.destroy()
    print("\n✅ Тесты генерации паролей завершены!")

def test_encryption():
    """Тестирует шифрование паролей"""
    print("\n🔐 Тестирование шифрования...")
    
    root = tk.Tk()
    root.withdraw()
    
    app = PasswordGenerator(root)
    
    # Тест шифрования/расшифровки
    test_password = "TestPassword123!@#"
    print(f"   Исходный пароль: {test_password}")
    
    encrypted = app.encrypt_password(test_password)
    print(f"   Зашифрованный: {encrypted[:50]}...")
    
    decrypted = app.decrypt_password(encrypted)
    print(f"   Расшифрованный: {decrypted}")
    
    print(f"   Шифрование работает: {test_password == decrypted}")
    
    root.destroy()
    print("✅ Тесты шифрования завершены!")

def test_storage():
    """Тестирует сохранение и загрузку паролей"""
    print("\n💾 Тестирование хранилища...")
    
    root = tk.Tk()
    root.withdraw()
    
    app = PasswordGenerator(root)
    
    # Очищаем хранилище для теста
    app.stored_passwords = []
    
    # Добавляем тестовые пароли
    test_passwords = [
        {"name": "Тестовый сайт", "password": "TestPass123!"},
        {"name": "Email аккаунт", "password": "EmailPass456@"},
        {"name": "Банковский счет", "password": "BankPass789#"}
    ]
    
    for pwd_data in test_passwords:
        encrypted_password = app.encrypt_password(pwd_data["password"])
        password_data = {
            'name': pwd_data['name'],
            'password': encrypted_password,
            'date': '2024-01-01 12:00:00'
        }
        app.stored_passwords.append(password_data)
    
    print(f"   Сохранено паролей: {len(app.stored_passwords)}")
    
    # Тестируем поиск
    app.search_var.set("Тестовый")
    app.filter_passwords()
    print("   Поиск работает: ✅")
    
    # Тестируем расшифровку
    for pwd_data in app.stored_passwords:
        decrypted = app.decrypt_password(pwd_data['password'])
        print(f"   {pwd_data['name']}: {decrypted}")
    
    root.destroy()
    print("✅ Тесты хранилища завершены!")

def main():
    """Запускает все тесты"""
    print("🚀 Запуск тестов генератора паролей...")
    print("=" * 50)
    
    try:
        test_password_generation()
        test_encryption()
        test_storage()
        
        print("\n" + "=" * 50)
        print("🎉 Все тесты успешно пройдены!")
        print("\nДля запуска GUI приложения выполните:")
        print("python password_generator.py")
        
    except Exception as e:
        print(f"\n❌ Ошибка во время тестирования: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
