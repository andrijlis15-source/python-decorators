from decorators import redis_cache

@redis_cache
def multiply(a, b):
    print(f"Обчислюю {a} * {b}")
    return a * b

# Виклики функції
print(multiply(2, 3))
print(multiply(2, 3))  
print(multiply(4, 5))
print(multiply(2, 3))  
