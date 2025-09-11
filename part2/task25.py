"""
Задача 5: Проверка палиндрома и анаграммы

Условие: Напишите две функции:

Проверка, является ли строка палиндромом (читается одинаково в обе стороны)
Проверка, являются ли две строки анаграммами (состоят из одних и тех же букв)
"""

def is_palindrome(text):
    # Оставляем только буквы и цифры, приводим к нижнему регистру
    clean_text = ""
    for char in text:
        if char.isalnum():
            clean_text += char.lower()
    
    # Проверяем палиндром
    return clean_text == clean_text[::-1]

def are_anagrams(str1, str2):
    # Оставляем только буквы, приводим к нижнему регистру
    clean_str1 = ""
    clean_str2 = ""
    
    for char in str1:
        if char.isalpha():
            clean_str1 += char.lower()
    
    for char in str2:
        if char.isalpha():
            clean_str2 += char.lower()
    
    # Если длины разные - не анаграммы
    if len(clean_str1) != len(clean_str2):
        return False
    
    # Подсчитываем частоту каждой буквы
    char_count1 = {}
    char_count2 = {}
    
    for char in clean_str1:
        char_count1[char] = char_count1.get(char, 0) + 1
    
    for char in clean_str2:
        char_count2[char] = char_count2.get(char, 0) + 1
    
    return char_count1 == char_count2

# Тестирование палиндромов
test_palindromes = [
    "А роза упала на лапу Азора",
    "Madam",
    "race car",
    "hello",
    "Noon",
    "12321"
]

print("Проверка палиндромов:")
for text in test_palindromes:
    result = is_palindrome(text)
    print(f"'{text}' - {'палиндром' if result else 'не палиндром'}")

# Тестирование анаграмм
print("\nПроверка анаграмм:")
test_anagrams = [
    ("listen", "silent"),
    ("evil", "vile"),
    ("hello", "world"),
    ("Tom Marvolo Riddle", "I am Lord Voldemort"),
    ("python", "typhon")
]

for str1, str2 in test_anagrams:
    result = are_anagrams(str1, str2)
    print(f"'{str1}' и '{str2}' - {'анаграммы' if result else 'не анаграммы'}")
