"""
Задача 5: Проверка пароля

Условие: Проверка надежности пароля. 
Пароль должен быть длиной >= 8 символов, содержать цифры и буквы. Программа подсчитывает уровень надежности.

Задание на понимание:
Вынести в константы все числовые значения отличные от нуля
Добавить возможность ввода собственных значений параметров проверки сложности 
"""

MIN_LENGTH = 8  # int константа
try:
    # Ввод пароля
    password = input("Введите пароль для проверки: ")
    
    # Инициализация переменных для проверок
    length_ok = None  # Начинаем с None
    has_digit = False  # Булевские флаги
    has_letter = False
    has_upper = False
    has_lower = False
    has_special = False
    
    # Проверка длины
    length_ok = len(password) >= MIN_LENGTH
    
    # Проверка символов в пароле
    for char in password:
        # Проверка на цифру
        if char.isdigit():
            has_digit = True
        # Проверка на букву
        if char.isalpha():
            has_letter = True
            # Дополнительные проверки регистра
            if char.isupper():
                has_upper = True
            if char.islower():
                has_lower = True
        # Проверка на специальный символ
        if not char.isalnum():  # Не буква и не цифра
            has_special = True
    
    # Подсчет уровня надежности
    strength_score = 0  # int для подсчета
    strength_level = None  # Уровень изначально None
    
    # Базовые требования
    if length_ok:
        strength_score += 2
    else:
        print(f"Пароль слишком короткий (минимум {MIN_LENGTH} символов)")
    
    if has_digit:
        strength_score += 1
    else:
        print("Добавьте хотя бы одну цифру")
    
    if has_letter:
        strength_score += 1
    else:
        print("Добавьте хотя бы одну букву")
    
    # Дополнительные баллы
    if has_upper and has_lower:
        strength_score += 1
        
    if has_special:
        strength_score += 2
    
    if len(password) >= 12:
        strength_score += 1
    
    if len(password) >= 16:
        strength_score += 1
    
    # Определение уровня надежности
    if strength_score >= 8:
        strength_level = "Очень надежный"
        is_acceptable = True
    elif strength_score >= 6:
        strength_level = "Надежный"
        is_acceptable = True
    elif strength_score >= 4:
        strength_level = "Средний"
        is_acceptable = length_ok and has_digit and has_letter
    elif strength_score >= 2:
        strength_level = "Слабый"
        is_acceptable = False
    else:
        strength_level = "Очень слабый"
        is_acceptable = False
    
    # Вывод результатов
    print(f"\n{'='*30}")
    print(f"Длина пароля: {len(password)}")
    print(f"Баллы надежности: {strength_score}/9")
    print(f"Уровень: {strength_level}")
    
    # Финальное решение
    if is_acceptable:
        print("Пароль принят")
    else:
        print("Пароль не соответствует требованиям")
        
        # Рекомендации
        if not (has_digit and has_letter and length_ok):
            print("\nМинимальные требования:")
            print("- Длина >= 8 символов")
            print("- Хотя бы одна цифра")
            print("- Хотя бы одна буква")
    
    # Демонстрация работы с None
    if strength_level is None:
        # Этот код не выполнится, но показывает проверку None
        print("Уровень не определен")
        
except KeyboardInterrupt:
    print("\nПроверка прервана пользователем")
except Exception as e:
    print(f"Ошибка при проверке пароля: {e}")