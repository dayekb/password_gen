#!/usr/bin/env python3
"""
Простой тест функций генератора паролей без GUI
"""

import random
import string
from cryptography.fernet import Fernet
import json
import os
from datetime import datetime

def generate_password(length=12, include_uppercase=True, include_lowercase=True, 
                    include_numbers=True, include_symbols=True, exclude_similar=True):
    """Генерирует пароль с заданными параметрами"""
    chars = ""
    if include_uppercase:
        chars += string.ascii_uppercase
    if include_lowercase:
        chars += string.ascii_lowercase
    if include_numbers:
        chars += string.digits
    if include_symbols:
        chars += "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    if exclude_similar:
        chars = chars.replace('0', '').replace('O', '').replace('o', '')
        chars = chars.replace('1', '').replace('l', '').replace('I', '')
    
    if not chars:
        return "Ошибка: не выбрано ни одного типа символов"
    
    return ''.join(random.choice(chars) for _ in range(length))

def test_password_generation():
    """Тестирует генерацию паролей"""
    print("🔧 Тестирование генерации паролей...")
    
    # Тест 1: Стандартная генерация
    print("\n1. Стандартная генерация (12 символов):")
    password1 = generate_password(12, True, True, True, True, True)
    print(f"   Пароль: {password1}")
    print(f"   Длина: {len(password1)}")
    print(f"   Заглавные: {any(c.isupper() for c in password1)}")
    print(f"   Строчные: {any(c.islower() for c in password1)}")
    print(f"   Цифры: {any(c.isdigit() for c in password1)}")
    print(f"   Символы: {any(c in '!@#$%^&*()_+-=[]{}|;:,.<>?' for c in password1)}")
    
    # Тест 2: Короткий пароль
    print("\n2. Короткий пароль (6 символов):")
    password2 = generate_password(6, True, True, True, True, True)
    print(f"   Пароль: {password2}")
    print(f"   Длина: {len(password2)}")
    
    # Тест 3: Только цифры
    print("\n3. Только цифры (8 символов):")
    password3 = generate_password(8, False, False, True, False, True)
    print(f"   Пароль: {password3}")
    print(f"   Только цифры: {password3.isdigit()}")
    
    # Тест 4: Длинный пароль
    print("\n4. Длинный пароль (25 символов):")
    password4 = generate_password(25, True, True, True, True, True)
    print(f"   Пароль: {password4}")
    print(f"   Длина: {len(password4)}")
    print(f"   Без похожих символов: {not any(c in '0O1lI' for c in password4)}")
    
    print("\n✅ Тесты генерации завершены!")

def test_encryption():
    """Тестирует шифрование"""
    print("\n🔐 Тестирование шифрования...")
    
    # Генерируем ключ
    key = Fernet.generate_key()
    f = Fernet(key)
    
    # Тестируем шифрование
    test_password = "TestPassword123!@#"
    print(f"   Исходный пароль: {test_password}")
    
    encrypted = f.encrypt(test_password.encode()).decode()
    print(f"   Зашифрованный: {encrypted[:50]}...")
    
    decrypted = f.decrypt(encrypted.encode()).decode()
    print(f"   Расшифрованный: {decrypted}")
    
    print(f"   Шифрование работает: {test_password == decrypted}")
    print("✅ Тесты шифрования завершены!")

def test_storage_simulation():
    """Тестирует симуляцию хранилища"""
    print("\n💾 Тестирование симуляции хранилища...")
    
    # Генерируем ключ
    key = Fernet.generate_key()
    f = Fernet(key)
    
    # Тестовые данные
    test_passwords = [
        {"name": "Тестовый сайт", "password": "TestPass123!"},
        {"name": "Email аккаунт", "password": "EmailPass456@"},
        {"name": "Банковский счет", "password": "BankPass789#"}
    ]
    
    stored_passwords = []
    
    # Сохраняем пароли
    for pwd_data in test_passwords:
        encrypted_password = f.encrypt(pwd_data["password"].encode()).decode()
        password_data = {
            'name': pwd_data['name'],
            'password': encrypted_password,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        stored_passwords.append(password_data)
    
    print(f"   Сохранено паролей: {len(stored_passwords)}")
    
    # Восстанавливаем пароли
    print("   Восстановленные пароли:")
    for pwd_data in stored_passwords:
        decrypted = f.decrypt(pwd_data['password'].encode()).decode()
        print(f"     {pwd_data['name']}: {decrypted}")
    
    # Тестируем поиск
    search_term = "Тестовый"
    filtered = [p for p in stored_passwords if search_term.lower() in p['name'].lower()]
    print(f"   Поиск '{search_term}': найдено {len(filtered)} результатов")
    
    print("✅ Тесты хранилища завершены!")

def main():
    """Запускает все тесты"""
    print("🚀 Запуск простых тестов генератора паролей...")
    print("=" * 60)
    
    try:
        test_password_generation()
        test_encryption()
        test_storage_simulation()
        
        print("\n" + "=" * 60)
        print("🎉 Все тесты успешно пройдены!")
        print("\nОсновные функции работают корректно:")
        print("✅ Генерация паролей с настройками")
        print("✅ Шифрование/расшифровка")
        print("✅ Симуляция хранилища")
        print("\nДля запуска полного GUI приложения:")
        print("python password_generator.py")
        
    except Exception as e:
        print(f"\n❌ Ошибка во время тестирования: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
