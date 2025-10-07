
cache = {}

def redis_cache(func):
    """
    Декоратор для кешування результатів функції в словнику.
    """
    def wrapper(*args, **kwargs):
        # Створюємо ключ із аргументів функції
        key = (args, tuple(sorted(kwargs.items())))
        if key in cache:
            print("Отримано з кешу")
            return cache[key]
        # Викликаємо функцію та зберігаємо результат у кеш
        result = func(*args, **kwargs)
        cache[key] = result
        print("Збережено у кеш")
        return result
    return wrapper
