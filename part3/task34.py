"""
Задача 4: Аппроксимация и интерполяция
Условие: Реализуйте методы интерполяции: линейную, полиномиальную (метод Лагранжа) и метод наименьших квадратов для линейной регрессии.
"""

import math

def linear_interpolation(x0, y0, x1, y1, x):
    """Линейная интерполяция между двумя точками"""
    if x1 == x0:
        return y0
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

def lagrange_interpolation(x_points, y_points, x):
    """
    Интерполяция методом Лагранжа
    Строит полином степени n-1 через n точек
    """
    n = len(x_points)
    if n != len(y_points):
        raise ValueError("Количество x и y должно совпадать")
    
    result = 0
    for i in range(n):
        # Вычисляем базисный полином Лагранжа L_i(x)
        L_i = 1
        for j in range(n):
            if i != j:
                L_i *= (x - x_points[j]) / (x_points[i] - x_points[j])
        
        result += y_points[i] * L_i
    
    return result

def newton_divided_differences(x_points, y_points):
    """Вычисление разделенных разностей для интерполяции Ньютона"""
    n = len(x_points)
    # Таблица разделенных разностей
    dd_table = [[0] * n for _ in range(n)]
    
    # Заполняем первый столбец значениями y
    for i in range(n):
        dd_table[i][0] = y_points[i]
    
    # Вычисляем разделенные разности
    for j in range(1, n):
        for i in range(n - j):
            dd_table[i][j] = (dd_table[i + 1][j - 1] - dd_table[i][j - 1]) / \
                             (x_points[i + j] - x_points[i])
    
    return dd_table

def newton_interpolation(x_points, y_points, x):
    """Интерполяция методом Ньютона с разделенными разностями"""
    n = len(x_points)
    dd_table = newton_divided_differences(x_points, y_points)
    
    result = dd_table[0][0]
    product = 1
    
    for i in range(1, n):
        product *= (x - x_points[i - 1])
        result += dd_table[0][i] * product
    
    return result

def linear_regression(x_points, y_points):
    """
    Линейная регрессия методом наименьших квадратов
    Находит коэффициенты a и b для y = ax + b
    """
    n = len(x_points)
    if n < 2:
        raise ValueError("Нужно минимум 2 точки")
    
    # Вычисляем необходимые суммы
    sum_x = sum(x_points)
    sum_y = sum(y_points)
    sum_xy = sum(x * y for x, y in zip(x_points, y_points))
    sum_x2 = sum(x ** 2 for x in x_points)
    
    # Коэффициенты линейной регрессии
    denominator = n * sum_x2 - sum_x ** 2
    if abs(denominator) < 1e-10:
        raise ValueError("Точки лежат на вертикальной прямой")
    
    a = (n * sum_xy - sum_x * sum_y) / denominator
    b = (sum_y - a * sum_x) / n
    
    # Вычисляем коэффициент детерминации R²
    y_mean = sum_y / n
    ss_tot = sum((y - y_mean) ** 2 for y in y_points)
    ss_res = sum((y - (a * x + b)) ** 2 for x, y in zip(x_points, y_points))
    
    r_squared = 1 - (ss_res / ss_tot) if ss_tot > 0 else 0
    
    return a, b, r_squared

def polynomial_regression(x_points, y_points, degree):
    """
    Полиномиальная регрессия степени degree
    Возвращает коэффициенты полинома от старшей степени к младшей
    """
    n = len(x_points)
    if n <= degree:
        raise ValueError(f"Нужно минимум {degree + 1} точек для полинома степени {degree}")
    
    # Формируем систему нормальных уравнений
    # A * coeffs = B
    A = [[0] * (degree + 1) for _ in range(degree + 1)]
    B = [0] * (degree + 1)
    
    for i in range(degree + 1):
        for j in range(degree + 1):
            A[i][j] = sum(x ** (i + j) for x in x_points)
        B[i] = sum(y * (x ** i) for x, y in zip(x_points, y_points))
    
    # Решаем систему методом Гаусса
    coeffs = gaussian_elimination(A, B)
    return coeffs

def gaussian_elimination(A, b):
    """Решение системы линейных уравнений методом Гаусса"""
    n = len(b)
    # Создаем копии, чтобы не изменять исходные данные
    A = [row[:] for row in A]
    b = b[:]
    
    # Прямой ход
    for k in range(n):
        # Частичный выбор главного элемента
        max_row = k
        for i in range(k + 1, n):
            if abs(A[i][k]) > abs(A[max_row][k]):
                max_row = i
        A[k], A[max_row] = A[max_row], A[k]
        b[k], b[max_row] = b[max_row], b[k]
        
        # Исключение
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            for j in range(k + 1, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
    
    # Обратный ход
    x = [0] * n
    for i in range(n - 1, -1, -1):
        x[i] = b[i]
        for j in range(i + 1, n):
            x[i] -= A[i][j] * x[j]
        x[i] /= A[i][i]
    
    return x

def spline_cubic_natural(x_points, y_points):
    """
    Построение натурального кубического сплайна
    Возвращает коэффициенты для каждого отрезка
    """
    n = len(x_points)
    h = [x_points[i+1] - x_points[i] for i in range(n-1)]
    
    # Система для нахождения вторых производных
    A = [[0] * n for _ in range(n)]
    b = [0] * n
    
    # Граничные условия (натуральный сплайн)
    A[0][0] = 1
    A[n-1][n-1] = 1
    
    # Заполняем систему уравнений
    for i in range(1, n-1):
        A[i][i-1] = h[i-1]
        A[i][i] = 2 * (h[i-1] + h[i])
        A[i][i+1] = h[i]
        b[i] = 6 * ((y_points[i+1] - y_points[i])/h[i] - 
                    (y_points[i] - y_points[i-1])/h[i-1])
    
    # Решаем систему
    M = gaussian_elimination(A, b)
    
    # Вычисляем коэффициенты для каждого отрезка
    coefficients = []
    for i in range(n-1):
        a = y_points[i]
        b_coef = (y_points[i+1] - y_points[i])/h[i] - h[i]*(2*M[i] + M[i+1])/6
        c = M[i]/2
        d = (M[i+1] - M[i])/(6*h[i])
        coefficients.append((a, b_coef, c, d))
    
    return coefficients

# Тестирование интерполяции
print("="*60)
print("ТЕСТИРОВАНИЕ МЕТОДОВ ИНТЕРПОЛЯЦИИ")
print("="*60)

# Тестовые данные
x_data = [0, 1, 2, 3, 4]
y_data = [1, 2.5, 3.5, 3.0, 1.5]

print("Исходные точки:")
for x, y in zip(x_data, y_data):
    print(f"  ({x}, {y})")

# Точки для интерполяции
test_points = [0.5, 1.5, 2.5, 3.5]

print("\nРезультаты интерполяции:")
print("-"*40)
print("x\tЛинейная\tЛагранж\t\tНьютон")
print("-"*40)

for x in test_points:
    # Линейная интерполяция (между ближайшими точками)
    for i in range(len(x_data) - 1):
        if x_data[i] <= x <= x_data[i+1]:
            linear = linear_interpolation(x_data[i], y_data[i], 
                                        x_data[i+1], y_data[i+1], x)
            break
    
    lagrange = lagrange_interpolation(x_data, y_data, x)
    newton = newton_interpolation(x_data, y_data, x)
    
    print(f"{x}\t{linear:.4f}\t\t{lagrange:.4f}\t\t{newton:.4f}")

# Линейная регрессия
print("\n" + "="*60)
print("ЛИНЕЙНАЯ РЕГРЕССИЯ")
print("="*60)

# Генерируем данные с шумом
import random
random.seed(42)
x_reg = [i for i in range(10)]
y_reg = [2*x + 1 + random.uniform(-1, 1) for x in x_reg]

a, b, r2 = linear_regression(x_reg, y_reg)
print(f"Уравнение прямой: y = {a:.3f}x + {b:.3f}")
print(f"Коэффициент детерминации R² = {r2:.4f}")

# Проверка предсказаний
print("\nПроверка предсказаний:")
for x in [2.5, 5.5, 8.5]:
    y_pred = a * x + b
    print(f"  x = {x} -> y = {y_pred:.3f}")

# Полиномиальная регрессия
print("\n" + "="*60)
print("ПОЛИНОМИАЛЬНАЯ РЕГРЕССИЯ")
print("="*60)

# Данные для полиномиальной регрессии
x_poly = [-2, -1, 0, 1, 2, 3]
y_poly = [4, 1, 1, 2, 5, 10]

# Полином 2-й степени
coeffs2 = polynomial_regression(x_poly, y_poly, 2)
print(f"Полином 2-й степени: y = {coeffs2[2]:.3f}x^2 + {coeffs2[1]:.3f}x + {coeffs2[0]:.3f}")

# Вычисляем значения полинома
def eval_polynomial(coeffs, x):
    """Вычисление значения полинома"""
    return sum(c * (x ** i) for i, c in enumerate(coeffs))

print("\nСравнение исходных и аппроксимированных значений:")
print("x\tИсходное\tПолином 2\tОшибка")
print("-"*40)
for x, y_true in zip(x_poly, y_poly):
    y_pred = eval_polynomial(coeffs2, x)
    error = abs(y_true - y_pred)
    print(f"{x}\t{y_true:.2f}\t\t{y_pred:.2f}\t\t{error:.4f}")    