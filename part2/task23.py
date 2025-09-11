"""
Задача 3: Подсчет и анализ символов

Условие: Напишите функцию, которая анализирует строку и возвращает словарь 
с количеством гласных, согласных, цифр и специальных символов.

Задание на понимание:
        Добавьте возможность работы со строками содержащими кириллицу. 

"""
def analyze_characters(text):
    vowels = "aeiouAEIOU"
    consonants = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
    
    stats = {
        "гласные": 0,
        "согласные": 0,
        "цифры": 0,
        "пробелы": 0,
        "специальные": 0
    }
    
    for char in text:
        if char in vowels:
            stats["гласные"] += 1
        elif char in consonants:
            stats["согласные"] += 1
        elif char.isdigit():
            stats["цифры"] += 1
        elif char.isspace():
            stats["пробелы"] += 1
        else:
            stats["специальные"] += 1
    
    return stats

# Тестирование
test_text = "Hello World! 123"
print(f"Текст: '{test_text}'")
print(f"Длина текста: {len(test_text)}")

result = analyze_characters(test_text)
print("\nАнализ символов:")
for category, count in result.items():
    print(f"  {category}: {count}")

# Проверка суммы
total = sum(result.values())
print(f"\nВсего символов подсчитано: {total}")