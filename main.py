from decorators import redis_cache

# Застосування декоратора
@redis_cache
def multiply(a, b):
    print(f"Обчислюю {a} * {b}")
    return a * b

# Виклики функції
print(multiply(2, 3))
print(multiply(2, 3))  # другий раз має взяти з кешу
print(multiply(4, 5))
print(multiply(2, 3))  # знову з кешу
