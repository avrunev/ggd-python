"""
Задача 5: Матричные операции и системы линейных уравнений
Условие: Реализуйте основные операции с матрицами и методы решения систем линейных уравнений: метод Гаусса, метод Крамера и метод итераций.
"""

import math

class Matrix:
    """Класс для работы с матрицами"""
    
    def __init__(self, data):
        """data - двумерный список"""
        self.data = [row[:] for row in data]  # Копируем данные
        self.rows = len(data)
        self.cols = len(data[0]) if data else 0
    
    def __str__(self):
        """Красивый вывод матрицы"""
        result = []
        for row in self.data:
            result.append("[" + " ".join(f"{x:8.3f}" for x in row) + "]")
        return "\n".join(result)
    
    def __add__(self, other):
        """Сложение матриц"""
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Размеры матриц не совпадают")
        
        result = [[self.data[i][j] + other.data[i][j] 
                  for j in range(self.cols)] 
                 for i in range(self.rows)]
        return Matrix(result)
    
    def __sub__(self, other):
        """Вычитание матриц"""
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Размеры матриц не совпадают")
        
        result = [[self.data[i][j] - other.data[i][j] 
                  for j in range(self.cols)] 
                 for i in range(self.rows)]
        return Matrix(result)
    
    def __mul__(self, other):
        """Умножение матрицы на число или матрицу"""
        if isinstance(other, (int, float)):
            # Умножение на скаляр
            result = [[self.data[i][j] * other 
                      for j in range(self.cols)] 
                     for i in range(self.rows)]
            return Matrix(result)
        
        elif isinstance(other, Matrix):
            # Умножение матриц
            if self.cols != other.rows:
                raise ValueError("Несовместимые размеры для умножения")
            
            result = [[sum(self.data[i][k] * other.data[k][j] 
                          for k in range(self.cols))
                      for j in range(other.cols)] 
                     for i in range(self.rows)]
            return Matrix(result)
    
    def transpose(self):
        """Транспонирование матрицы"""
        result = [[self.data[j][i] for j in range(self.rows)] 
                 for i in range(self.cols)]
        return Matrix(result)
    
    def determinant(self):
        """Вычисление определителя"""
        if self.rows != self.cols:
            raise ValueError("Определитель существует только для квадратных матриц")
        
        n = self.rows
        if n == 1:
            return self.data[0][0]
        
        if n == 2:
            return self.data[0][0] * self.data[1][1] - self.data[0][1] * self.data[1][0]
        
        # Метод разложения по первой строке
        det = 0
        for j in range(n):
            # Создаем минор
            minor = []
            for i in range(1, n):
                row = []
                for k in range(n):
                    if k != j:
                        row.append(self.data[i][k])
                minor.append(row)
            
            cofactor = ((-1) ** j) * self.data[0][j] * Matrix(minor).determinant()
            det += cofactor
        
        return det
    
    def inverse(self):
        """Обратная матрица методом Гаусса-Жордана"""
        if self.rows != self.cols:
            raise ValueError("Обратная матрица существует только для квадратных матриц")
        
        n = self.rows
        # Создаем расширенную матрицу [A|E]
        augmented = [self.data[i][:] + [1 if i == j else 0 for j in range(n)] 
                    for i in range(n)]
        
        # Прямой ход
        for i in range(n):
            # Поиск максимального элемента в столбце
            max_row = i
            for k in range(i + 1, n):
                if abs(augmented[k][i]) > abs(augmented[max_row][i]):
                    max_row = k
            
            augmented[i], augmented[max_row] = augmented[max_row], augmented[i]
            
            # Проверка на вырожденность
            if abs(augmented[i][i]) < 1e-10:
                raise ValueError("Матрица вырожденная")
            
            # Нормализация строки
            pivot = augmented[i][i]
            for j in range(2 * n):
                augmented[i][j] /= pivot
            
            # Обнуление столбца
            for k in range(n):
                if k != i:
                    factor = augmented[k][i]
                    for j in range(2 * n):
                        augmented[k][j] -= factor * augmented[i][j]
        
        # Извлекаем обратную матрицу
        inverse = [[augmented[i][j] for j in range(n, 2 * n)] 
                  for i in range(n)]
        return Matrix(inverse)

def solve_gauss(A, b):
    """Решение системы Ax = b методом Гаусса с выбором главного элемента"""
    n = len(b)
    # Создаем копии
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
        
        # Проверка на вырожденность
        if abs(A[k][k]) < 1e-10:
            raise ValueError("Система не имеет единственного решения")
        
        # Исключение
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            for j in range(k, n):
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

def solve_cramer(A, b):
    """Решение системы методом Крамера"""
    n = len(b)
    if len(A) != n or any(len(row) != n for row in A):
        raise ValueError("Матрица должна быть квадратной")
    
    # Вычисляем определитель основной матрицы
    det_A = Matrix(A).determinant()
    
    if abs(det_A) < 1e-10:
        raise ValueError("Система не имеет единственного решения (det = 0)")
    
    x = []
    for j in range(n):
        # Заменяем j-й столбец на вектор b
        A_j = [row[:] for row in A]
        for i in range(n):
            A_j[i][j] = b[i]
        
        det_j = Matrix(A_j).determinant()
        x.append(det_j / det_A)
    
    return x

def solve_jacobi(A, b, x0=None, max_iter=100, tol=1e-6):
    """
    Решение системы методом Якоби (простых итераций)
    x0 - начальное приближение
    """
    n = len(b)
    if x0 is None:
        x0 = [0] * n
    
    x = x0[:]
    x_new = [0] * n
    
    for iteration in range(max_iter):
        for i in range(n):
            s = b[i]
            for j in range(n):
                if i != j:
                    s -= A[i][j] * x[j]
            x_new[i] = s / A[i][i]
        
        # Проверка сходимости
        error = max(abs(x_new[i] - x[i]) for i in range(n))
        if error < tol:
            return x_new, iteration + 1
        
        x = x_new[:]
    
    return x, max_iter

def solve_seidel(A, b, x0=None, max_iter=100, tol=1e-6):
    """
    Решение системы методом Гаусса-Зейделя
    Использует обновленные значения сразу
    """
    n = len(b)
    if x0 is None:
        x0 = [0] * n
    
    x = x0[:]
    
    for iteration in range(max_iter):
        x_old = x[:]
        
        for i in range(n):
            s = b[i]
            for j in range(n):
                if i != j:
                    s -= A[i][j] * x[j]
            x[i] = s / A[i][i]
        
        # Проверка сходимости
        error = max(abs(x[i] - x_old[i]) for i in range(n))
        if error < tol:
            return x, iteration + 1
    
    return x, max_iter

# Тестирование
print("="*60)
print("МАТРИЧНЫЕ ОПЕРАЦИИ")
print("="*60)

# Создаем матрицы
A = Matrix([[2, 1, -1],
            [-3, -1, 2],
            [-2, 1, 2]])

B = Matrix([[1, 0, 2],
            [0, 1, 1],
            [2, 1, 0]])

print("Матрица A:")
print(A)
print("\nМатрица B:")
print(B)

print("\nA + B:")
print(A + B)

print("\nA * B:")
print(A * B)

print("\nТранспонированная A:")
print(A.transpose())

print(f"\nОпределитель A: {A.determinant():.3f}")
print(f"Определитель B: {B.determinant():.3f}")

print("\nОбратная матрица A⁻¹:")
A_inv = A.inverse()
print(A_inv)

print("\nПроверка: A * A⁻¹:")
print(A * A_inv)

# Решение системы линейных уравнений
print("\n" + "="*60)
print("РЕШЕНИЕ СИСТЕМЫ ЛИНЕЙНЫХ УРАВНЕНИЙ")
print("="*60)

# Система: 2x + y - z = 8
#         -3x - y + 2z = -11
#         -2x + y + 2z = -3
A_system = [[2, 1, -1],
            [-3, -1, 2],
            [-2, 1, 2]]
b_system = [8, -11, -3]

print("Система уравнений:")
for i, row in enumerate(A_system):
    eq = " + ".join(f"{coef}*x{j+1}" if coef >= 0 else f"({coef})*x{j+1}" 
                   for j, coef in enumerate(row))
    print(f"  {eq} = {b_system[i]}")

# Метод Гаусса
x_gauss = solve_gauss(A_system, b_system)
print(f"\nМетод Гаусса: x = {x_gauss}")

# Метод Крамера
x_cramer = solve_cramer(A_system, b_system)
print(f"Метод Крамера: x = {x_cramer}")

# Метод Якоби
x_jacobi, iter_jacobi = solve_jacobi(A_system, b_system)
print(f"Метод Якоби: x = {x_jacobi} (итераций: {iter_jacobi})")

# Метод Гаусса-Зейделя
x_seidel, iter_seidel = solve_seidel(A_system, b_system)
print(f"Метод Гаусса-Зейделя: x = {x_seidel} (итераций: {iter_seidel})")

# Проверка решения
print("\nПроверка (A*x = b):")
for i in range(len(b_system)):
    result = sum(A_system[i][j] * x_gauss[j] for j in range(len(x_gauss)))
    print(f"  Уравнение {i+1}: {result:.3f} = {b_system[i]}")
