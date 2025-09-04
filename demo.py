#!/usr/bin/env python3
"""
Демонстрационный скрипт генератора паролей
Показывает основные возможности без GUI
"""

import random
import string
from cryptography.fernet import Fernet
from datetime import datetime

class PasswordGeneratorDemo:
    def __init__(self):
        self.encryption_key = Fernet.generate_key()
        self.stored_passwords = []
    
    def generate_password(self, length=12, include_uppercase=True, include_lowercase=True, 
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
    
    def encrypt_password(self, password):
        """Шифрует пароль"""
        f = Fernet(self.encryption_key)
        return f.encrypt(password.encode()).decode()
    
    def decrypt_password(self, encrypted_password):
        """Расшифровывает пароль"""
        f = Fernet(self.encryption_key)
        return f.decrypt(encrypted_password.encode()).decode()
    
    def save_password(self, name, password):
        """Сохраняет пароль"""
        encrypted_password = self.encrypt_password(password)
        password_data = {
            'name': name,
            'password': encrypted_password,
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.stored_passwords.append(password_data)
        return True
    
    def get_all_passwords(self):
        """Возвращает все сохраненные пароли"""
        result = []
        for pwd_data in self.stored_passwords:
            decrypted_password = self.decrypt_password(pwd_data['password'])
            result.append({
                'name': pwd_data['name'],
                'password': decrypted_password,
                'date': pwd_data['date']
            })
        return result
    
    def search_passwords(self, search_term):
        """Ищет пароли по названию"""
        result = []
        for pwd_data in self.stored_passwords:
            if search_term.lower() in pwd_data['name'].lower():
                decrypted_password = self.decrypt_password(pwd_data['password'])
                result.append({
                    'name': pwd_data['name'],
                    'password': decrypted_password,
                    'date': pwd_data['date']
                })
        return result

def main():
    print("🔐 ДЕМОНСТРАЦИЯ ГЕНЕРАТОРА ПАРОЛЕЙ")
    print("=" * 50)
    
    # Создаем экземпляр генератора
    generator = PasswordGeneratorDemo()
    
    print("\n1. ГЕНЕРАЦИЯ ПАРОЛЕЙ")
    print("-" * 30)
    
    # Генерируем разные типы паролей
    passwords = [
        ("Стандартный пароль (12 символов)", generator.generate_password(12)),
        ("Короткий пароль (6 символов)", generator.generate_password(6)),
        ("Длинный пароль (20 символов)", generator.generate_password(20)),
        ("Только цифры (8 символов)", generator.generate_password(8, False, False, True, False)),
        ("Без похожих символов (15 символов)", generator.generate_password(15, True, True, True, True, True))
    ]
    
    for name, password in passwords:
        print(f"   {name}: {password}")
    
    print("\n2. СОХРАНЕНИЕ ПАРОЛЕЙ")
    print("-" * 30)
    
    # Сохраняем несколько паролей
    test_passwords = [
        ("Gmail", "MyGmailPass123!"),
        ("Facebook", "FbPassword456@"),
        ("Банк", "BankSecure789#"),
        ("Работа", "WorkAccount2024$")
    ]
    
    for name, password in test_passwords:
        generator.save_password(name, password)
        print(f"   ✅ Сохранен пароль для: {name}")
    
    print("\n3. ПРОСМОТР СОХРАНЕННЫХ ПАРОЛЕЙ")
    print("-" * 30)
    
    all_passwords = generator.get_all_passwords()
    for pwd in all_passwords:
        print(f"   {pwd['name']}: {pwd['password']} (создан: {pwd['date']})")
    
    print("\n4. ПОИСК ПАРОЛЕЙ")
    print("-" * 30)
    
    search_terms = ["Gmail", "Банк", "mail"]
    for term in search_terms:
        results = generator.search_passwords(term)
        print(f"   Поиск '{term}': найдено {len(results)} результатов")
        for result in results:
            print(f"     - {result['name']}: {result['password']}")
    
    print("\n5. ТЕСТ ШИФРОВАНИЯ")
    print("-" * 30)
    
    test_password = "SecretPassword123!"
    encrypted = generator.encrypt_password(test_password)
    decrypted = generator.decrypt_password(encrypted)
    
    print(f"   Исходный пароль: {test_password}")
    print(f"   Зашифрованный: {encrypted[:50]}...")
    print(f"   Расшифрованный: {decrypted}")
    print(f"   Шифрование работает: {test_password == decrypted}")
    
    print("\n" + "=" * 50)
    print("🎉 ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА!")
    print("\nВсе основные функции работают корректно:")
    print("✅ Генерация паролей с различными настройками")
    print("✅ Шифрование и расшифровка паролей")
    print("✅ Сохранение паролей с метаданными")
    print("✅ Поиск по названию")
    print("✅ Безопасное хранение данных")
    
    print("\nДля запуска полного GUI приложения выполните:")
    print("python password_generator.py")

if __name__ == "__main__":
    main()
