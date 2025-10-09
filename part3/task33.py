"""
Задача 3: Решение уравнений численными методами
Условие: Реализуйте методы поиска корней уравнения: метод бисекции (деления пополам), метод Ньютона и метод секущих.
"""

import math

def bisection_method(func, a, b, eps=1e-6, max_iter=100):
    """
    Метод бисекции (деления пополам)
    Требует, чтобы f(a) и f(b) имели разные знаки
    """
    if func(a) * func(b) > 0:
        raise ValueError("f(a) и f(b) должны иметь разные знаки")
    
    iteration = 0
    history = []
    
    while abs(b - a) > eps and iteration < max_iter:
        c = (a + b) / 2
        fc = func(c)
        
        history.append({
            'iter': iteration,
            'a': a,
            'b': b,
            'c': c,
            'f(c)': fc,
            'interval': b - a
        })
        
        if abs(fc) < eps:
            return c, history
        
        if func(a) * fc < 0:
            b = c
        else:
            a = c
        
        iteration += 1
    
    return (a + b) / 2, history

def newton_method(func, df, x0, eps=1e-6, max_iter=100):
    """
    Метод Ньютона (касательных)
    df - производная функции func
    """
    x = x0
    history = []
    
    for iteration in range(max_iter):
        fx = func(x)
        dfx = df(x)
        
        if abs(dfx) < eps:
            raise ValueError("Производная близка к нулю")
        
        history.append({
            'iter': iteration,
            'x': x,
            'f(x)': fx,
            "f'(x)": dfx
        })
        
        if abs(fx) < eps:
            return x, history
        
        x_new = x - fx / dfx
        
        if abs(x_new - x) < eps:
            return x_new, history
        
        x = x_new
    
    return x, history

def secant_method(func, x0, x1, eps=1e-6, max_iter=100):
    """
    Метод секущих
    Не требует вычисления производной
    """
    history = []
    
    for iteration in range(max_iter):
        f0 = func(x0)
        f1 = func(x1)
        
        history.append({
            'iter': iteration,
            'x0': x0,
            'x1': x1,
            'f(x0)': f0,
            'f(x1)': f1
        })
        
        if abs(f1) < eps:
            return x1, history
        
        if abs(f1 - f0) < eps:
            raise ValueError("Деление на ноль в методе секущих")
        
        x_new = x1 - f1 * (x1 - x0) / (f1 - f0)
        
        if abs(x_new - x1) < eps:
            return x_new, history
        
        x0, x1 = x1, x_new
    
    return x1, history

def fixed_point_iteration(g, x0, eps=1e-6, max_iter=100):
    """
    Метод простой итерации
    Решает уравнение x = g(x)
    """
    x = x0
    history = []
    
    for iteration in range(max_iter):
        x_new = g(x)
        
        history.append({
            'iter': iteration,
            'x': x,
            'g(x)': x_new,
            'error': abs(x_new - x)
        })
        
        if abs(x_new - x) < eps:
            return x_new, history
        
        x = x_new
    
    return x, history

# Тестовые функции и их производные
def f1(x):
    """f(x) = x^3 - 2x - 5"""
    return x**3 - 2*x - 5

def df1(x):
    """f'(x) = 3x^2 - 2"""
    return 3*x**2 - 2

def f2(x):
    """f(x) = cos(x) - x"""
    return math.cos(x) - x

def df2(x):
    """f'(x) = -sin(x) - 1"""
    return -math.sin(x) - 1

def f3(x):
    """f(x) = e^x - 3x^2"""
    return math.exp(x) - 3*x**2

def df3(x):
    """f'(x) = e^x - 6x"""
    return math.exp(x) - 6*x

# Тестирование методов
print("Решение уравнения x^3 - 2x - 5 = 0")
print("="*50)

# Метод бисекции
root_bisect, hist_bisect = bisection_method(f1, 2, 3)
print(f"Метод бисекции: x = {root_bisect:.6f}")
print(f"Количество итераций: {len(hist_bisect)}")
print(f"Проверка: f({root_bisect:.6f}) = {f1(root_bisect):.2e}")

# Метод Ньютона
root_newton, hist_newton = newton_method(f1, df1, 2)
print(f"\nМетод Ньютона: x = {root_newton:.6f}")
print(f"Количество итераций: {len(hist_newton)}")
print(f"Проверка: f({root_newton:.6f}) = {f1(root_newton):.2e}")

# Метод секущих
root_secant, hist_secant = secant_method(f1, 2, 3)
print(f"\nМетод секущих: x = {root_secant:.6f}")
print(f"Количество итераций: {len(hist_secant)}")
print(f"Проверка: f({root_secant:.6f}) = {f1(root_secant):.2e}")

# Сравнение сходимости методов
print("\n" + "="*50)
print("Решение уравнения cos(x) - x = 0")

root_b, hist_b = bisection_method(f2, 0, 1)
root_n, hist_n = newton_method(f2, df2, 0.5)
root_s, hist_s = secant_method(f2, 0, 1)

print(f"Бисекция: {root_b:.6f} за {len(hist_b)} итераций")
print(f"Ньютон: {root_n:.6f} за {len(hist_n)} итераций")
print(f"Секущие: {root_s:.6f} за {len(hist_s)} итераций")

# Поиск всех корней в интервале
def find_all_roots(func, a, b, n_intervals=100, eps=1e-6):
    """Поиск всех корней функции в интервале [a, b]"""
    roots = []
    h = (b - a) / n_intervals
    
    for i in range(n_intervals):
        x1 = a + i * h
        x2 = a + (i + 1) * h
        
        if func(x1) * func(x2) < 0:
            try:
                root, _ = bisection_method(func, x1, x2, eps)
                # Проверяем, что корень не дубликат
                if not any(abs(root - r) < eps*10 for r in roots):
                    roots.append(root)
            except:
                pass
    
    return sorted(roots)

# Пример поиска всех корней
def f_multi(x):
    """Функция с несколькими корнями"""
    return (x - 1) * (x - 2) * (x - 3)

roots = find_all_roots(f_multi, 0, 4)
print(f"\nВсе корни (x-1)(x-2)(x-3) = 0 в [0, 4]: {roots}")
