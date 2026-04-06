squares = [x**2 for x in range(1, 11)]
print("1.", squares)

days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
week_dict = {day: i+1 for i, day in enumerate(days)}
print("2.", week_dict)

libraries = ["Django", "FastAPI", "Numpy", "PYTHON", "Pandas", "FASTAPI", "Python", "random"]
tags_set = {lib.lower() for lib in libraries}
print("3.", tags_set)

numbers = [1, 3, 4, 87, 98, 15, 7, 4]
even_numbers = [x for x in numbers if x % 2 == 0]
print("4.", even_numbers)

from math import factorial
factorial_dict = {n: factorial(n) for n in range(1, 6)}
print("5.", factorial_dict)

def my_factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

factorial_dict2 = {n: my_factorial(n) for n in range(1, 6)}
print("5 (без import):", factorial_dict2)