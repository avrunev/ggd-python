"""
Задача 1: Вычисление статистических показателей

Условие: Реализовать функции для вычисления среднего арифметического, дисперсии, 
         стандартного отклонения и коэффициента вариации для списка чисел.
"""

import math

def calculate_mean(numbers):
    """Среднее арифметическое"""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def calculate_variance(numbers, sample=True):
    """
    Дисперсия
    sample=True - выборочная дисперсия (делим на n-1)
    sample=False - генеральная дисперсия (делим на n)
    """
    if len(numbers) < 2:
        return 0
    
    mean = calculate_mean(numbers)
    squared_diff = [(x - mean) ** 2 for x in numbers]
    
    if sample:
        return sum(squared_diff) / (len(numbers) - 1)
    else:
        return sum(squared_diff) / len(numbers)

def calculate_std_dev(numbers, sample=True):
    """Стандартное отклонение"""
    return math.sqrt(calculate_variance(numbers, sample))

def calculate_cv(numbers):
    """Коэффициент вариации (в процентах)"""
    mean = calculate_mean(numbers)
    if mean == 0:
        return float('inf')
    std_dev = calculate_std_dev(numbers)
    return (std_dev / abs(mean)) * 100

def calculate_percentile(numbers, percentile):
    """Вычисление перцентиля"""
    if not numbers:
        return None
    
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    
    # Позиция в отсортированном массиве
    position = (percentile / 100) * (n - 1)
    
    # Если позиция целая
    if position == int(position):
        return sorted_numbers[int(position)]
    
    # Интерполяция между двумя значениями
    lower = int(math.floor(position))
    upper = int(math.ceil(position))
    weight = position - lower
    
    return sorted_numbers[lower] * (1 - weight) + sorted_numbers[upper] * weight

# Тестирование
data = [10, 12, 15, 18, 20, 22, 25, 30, 35, 40]
print(f"Данные: {data}")
print(f"Среднее: {calculate_mean(data):.2f}")
print(f"Дисперсия (выборочная): {calculate_variance(data):.2f}")
print(f"Стандартное отклонение: {calculate_std_dev(data):.2f}")
print(f"Коэффициент вариации: {calculate_cv(data):.2f}%")
print(f"Медиана (50-й перцентиль): {calculate_percentile(data, 50):.2f}")
print(f"25-й перцентиль: {calculate_percentile(data, 25):.2f}")
print(f"75-й перцентиль: {calculate_percentile(data, 75):.2f}")

# Расширенный анализ
def statistical_summary(numbers):
    """Полная статистическая сводка"""
    if not numbers:
        return "Нет данных"
    
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    
    result = {
        "Количество": n,
        "Минимум": min(numbers),
        "Максимум": max(numbers),
        "Размах": max(numbers) - min(numbers),
        "Среднее": calculate_mean(numbers),
        "Медиана": calculate_percentile(numbers, 50),
        "Q1": calculate_percentile(numbers, 25),
        "Q3": calculate_percentile(numbers, 75),
        "IQR": calculate_percentile(numbers, 75) - calculate_percentile(numbers, 25),
        "Дисперсия": calculate_variance(numbers),
        "Ст. отклонение": calculate_std_dev(numbers),
        "Коэф. вариации": calculate_cv(numbers)
    }
    
    return result

# Вывод сводки
summary = statistical_summary(data)
print("\nСтатистическая сводка:")
for key, value in summary.items():
    if isinstance(value, float):
        print(f"{key}: {value:.2f}")
    else:
        print(f"{key}: {value}")
