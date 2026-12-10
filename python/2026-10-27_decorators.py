"""Practice: Decorators
Date sequence: 27 October 2026 (learning-plan order; not a historical commit claim).
"""

def log_call(func):
    def wrapper(*args, **kwargs):
        print("Running:", func.__name__)
        return func(*args, **kwargs)
    return wrapper

@log_call
def add(a, b):
    return a + b

print(add(4, 6))
