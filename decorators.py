cache = {}

def redis_cache(func):
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key in cache:
            print("Отримано з кешу")
            return cache[key]
        result = func(*args, **kwargs)
        cache[key] = result
        print("Збережено у кеш")
        return result
    return wrapper
