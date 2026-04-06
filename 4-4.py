def decorator(func):
    def wrapper(*args, **kwargs):
        print("Функция", func.__name__, "вызвана с аргументами:")
        print("Позиционные аргументы:", args)
        print("Именованные аргументы:", kwargs)
        result = func(*args, **kwargs)
        print("Площадь прямоугольника:", result)
        return result
    return wrapper

@decorator
def calculate_area(length, width):
    return length * width

a = float(input("Введите длину: "))
b = float(input("Введите ширину: "))

calculate_area(a, b)