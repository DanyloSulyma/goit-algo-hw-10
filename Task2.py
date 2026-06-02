import numpy as np
import scipy.integrate as spi


# Визначення функції та меж інтегрування
def f(x):
    return x**2


a = 0  # Нижня межа
b = 2  # Верхня межа

# 1. Метод Монте-Карло
N = 1000000  # Кількість випадкових точок (чим більше, тим точніше)

# Генеруємо випадкові координати X та Y у межах прямокутника
# Максимальне значення Y на відрізку [0, 2] для x^2 дорівнює 4
y_max = f(b)
x_rand = np.random.uniform(a, b, N)
y_rand = np.random.uniform(0, y_max, N)

# Рахуємо кількість точок, які знаходяться під кривою
points_under_curve = np.sum(y_rand < f(x_rand))

# Площа прямокутника, що обмежує область
box_area = (b - a) * y_max

# Обчислення інтеграла методом Монте-Карло
mc_integral = box_area * (points_under_curve / N)

# 2. Аналітичний розрахунок за допомогою scipy.integrate.quad
quad_integral, quad_error = spi.quad(f, a, b)

# Виведення результатів
print(f"Інтеграл методом Монте-Карло ({N} точок): {mc_integral}")
print(f"Інтеграл функцією quad: {quad_integral}")
print(f"Абсолютна похибка Монте-Карло: {abs(quad_integral - mc_integral)}")
