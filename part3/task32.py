"""
Задача 2: Численное интегрирование
Условие: Реализуйте численное интегрирование функций методами прямоугольников, трапеций и Симпсона.
"""

import math

def rectangle_method(func, a, b, n=1000, method='middle'):
    """
    Метод прямоугольников
    method: 'left', 'right', 'middle'
    """
    h = (b - a) / n
    total = 0
    
    for i in range(n):
        if method == 'left':
            x = a + i * h
        elif method == 'right':
            x = a + (i + 1) * h
        else:  # middle
            x = a + (i + 0.5) * h
        
        total += func(x)
    
    return total * h

def trapezoidal_method(func, a, b, n=1000):
    """Метод трапеций"""
    h = (b - a) / n
    total = func(a) + func(b)
    
    for i in range(1, n):
        x = a + i * h
        total += 2 * func(x)
    
    return total * h / 2

def simpson_method(func, a, b, n=1000):
    """
    Метод Симпсона (парабол)
    n должно быть четным
    """
    if n % 2 != 0:
        n += 1
    
    h = (b - a) / n
    total = func(a) + func(b)
    
    # Суммируем значения в четных точках (коэффициент 2)
    for i in range(2, n, 2):
        x = a + i * h
        total += 2 * func(x)
    
    # Суммируем значения в нечетных точках (коэффициент 4)
    for i in range(1, n, 2):
        x = a + i * h
        total += 4 * func(x)
    
    return total * h / 3

def monte_carlo_integration(func, a, b, n=10000):
    """Метод Монте-Карло для интегрирования"""
    import random
    
    total = 0
    for _ in range(n):
        x = random.uniform(a, b)
        total += func(x)
    
    return (b - a) * total / n

# Тестовые функции
def f1(x):
    """f(x) = x^2"""
    return x ** 2

def f2(x):
    """f(x) = sin(x)"""
    return math.sin(x)

def f3(x):
    """f(x) = e^(-x^2) - функция Гаусса"""
    return math.exp(-x**2)

def f4(x):
    """f(x) = 1/x"""
    if x == 0:
        return float('inf')
    return 1 / x

# Тестирование методов
print("Интегрирование f(x) = x^2 от 0 до 1")
print("Точное значение: 1/3 = 0.3333...")
print(f"Метод прямоугольников (левых): {rectangle_method(f1, 0, 1, 1000, 'left'):.6f}")
print(f"Метод прямоугольников (средних): {rectangle_method(f1, 0, 1, 1000, 'middle'):.6f}")
print(f"Метод трапеций: {trapezoidal_method(f1, 0, 1, 1000):.6f}")
print(f"Метод Симпсона: {simpson_method(f1, 0, 1, 1000):.6f}")
print(f"Метод Монте-Карло: {monte_carlo_integration(f1, 0, 1, 10000):.6f}")

print("\n" + "="*50)
print("Интегрирование f(x) = sin(x) от 0 до π")
print(f"Точное значение: 2.0")
print(f"Метод прямоугольников: {rectangle_method(f2, 0, math.pi, 1000):.6f}")
print(f"Метод трапеций: {trapezoidal_method(f2, 0, math.pi, 1000):.6f}")
print(f"Метод Симпсона: {simpson_method(f2, 0, math.pi, 1000):.6f}")

# Адаптивное интегрирование
def adaptive_simpson(func, a, b, eps=1e-6, max_depth=10):
    """Адаптивный метод Симпсона с контролем точности"""
    def simpson_step(f, a, b):
        c = (a + b) / 2
        h = (b - a) / 6
        return h * (f(a) + 4*f(c) + f(b))
    
    def recursive_simpson(f, a, b, eps, whole, depth):
        c = (a + b) / 2
        left = simpson_step(f, a, c)
        right = simpson_step(f, c, b)
        
        if depth <= 0 or abs(left + right - whole) < 15 * eps:
            return left + right
        
        return (recursive_simpson(f, a, c, eps/2, left, depth-1) +
                recursive_simpson(f, c, b, eps/2, right, depth-1))
    
    whole = simpson_step(func, a, b)
    return recursive_simpson(func, a, b, eps, whole, max_depth)

print("\nАдаптивный метод Симпсона для e^(-x^2) от -2 до 2:")
result = adaptive_simpson(f3, -2, 2)
print(f"Результат: {result:.6f}")
print(f"Приближение к √π: {math.sqrt(math.pi):.6f}")