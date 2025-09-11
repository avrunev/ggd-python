"""
Задача 1: Обращение к символам и срезы

Условие: Напишите программу, которая принимает строку и выводит:

Первый и последний символ
Каждый второй символ
Строку в обратном порядке
Средний символ (или два средних, если длина четная)

"""

def analyze_string(s):
    if len(s) == 0:
        print("Строка пустая")
        return
    
    # Первый и последний символ
    print(f"Первый символ: '{s[0]}'")
    print(f"Последний символ: '{s[-1]}'")
    
    # Каждый второй символ
    print(f"Каждый второй символ: '{s[::2]}'")
    
    # Строка в обратном порядке
    print(f"Обратный порядок: '{s[::-1]}'")
    
    # Средний символ(ы)
    length = len(s)
    if length % 2 == 1:
        middle = length // 2
        print(f"Средний символ: '{s[middle]}'")
    else:
        middle1 = length // 2 - 1
        middle2 = length // 2
        print(f"Средние символы: '{s[middle1:middle2+1]}'")

test_string = "Python"
print(f"Исходная строка: '{test_string}'")
analyze_string(test_string)
print()

test_string2 = "Hello"
print(f"Исходная строка: '{test_string2}'")
analyze_string(test_string2)