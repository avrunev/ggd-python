"""
Задача 4: Калькулятор оценки
Условие: Перевести числовую оценку (0-100) в буквенную (A, B, C, D, F). Учитывать бонусные баллы и штрафы за опоздание.


Элементы языка:
Встроенные функции min и max
Списки
Оператор in в логическом выражении
Спец. символы '\n'

Задание на понимание:
Вынести в константы все значения используемые в условаях. Проверить поведение программы при изменении их значений
"""

try:
    # Основная оценка
    score = float(input("Введите оценку (0-100): "))
    
    # Валидация диапазона
    if not (0 <= score <= 100):
        raise ValueError("Оценка должна быть от 0 до 100")
    
    # Бонусные баллы (может быть None)
    bonus_input = input("Есть бонусные баллы? (введите число или нажмите Enter): ")
    
    # Обработка пустого ввода
    if bonus_input == "":
        bonus = None  # Используем None для отсутствия бонуса
    else:
        bonus = float(bonus_input)
        # Проверка корректности бонуса
        if bonus < 0:
            print("Бонус не может быть отрицательным")
            bonus = 0
    
    # Штраф за опоздание (булевский тип)
    late_input = input("Работа сдана с опозданием? (да/нет): ").lower()
    is_late = late_input in ["да", "yes", "y", "д"]  # Множественная проверка
    
    # Применение модификаторов
    final_score = score
    
    # Добавление бонуса если он есть
    if bonus is not None:
        final_score += bonus
        print(f"Добавлен бонус: {bonus}")
    
    # Штраф за опоздание - 10%
    if is_late:
        penalty = final_score * 0.1
        final_score -= penalty
        print(f"Применен штраф за опоздание: -{penalty:.2f}")
    
    # Ограничение диапазона
    final_score = max(0, min(100, final_score))  # Между 0 и 100
    
    # Определение буквенной оценки
    letter_grade = None  # Инициализация
    
    # Цепочка условий
    if final_score >= 90:
        letter_grade = "A"
        comment = "Отлично!"
    elif final_score >= 80:
        letter_grade = "B"
        comment = "Хорошо!"
    elif final_score >= 70:
        letter_grade = "C"
        comment = "Удовлетворительно"
    elif final_score >= 60:
        letter_grade = "D"
        comment = "Слабо"
    else:
        letter_grade = "F"
        comment = "Неудовлетворительно"
    
    # Вывод результатов
    print(f"\nИтоговая оценка: {final_score:.1f}/100")
    print(f"Буквенная оценка: {letter_grade}")
    print(f"Комментарий: {comment}")
    
    # Дополнительная логика
    if final_score >= 60 and is_late:
        print("Совет: В следующий раз сдавайте вовремя для лучшего результата")
    elif final_score < 60:
        print("Требуется пересдача")
        
except ValueError as e:
    print(f"Ошибка ввода: {e}")
except TypeError:
    print("Ошибка типа данных при вычислениях")
except Exception as e:
    print(f"Произошла ошибка: {e}")