"""Practice: Generators
Date sequence: 25 October 2026 (learning-plan order; not a historical commit claim).
"""

def even_numbers(limit):
    for number in range(0, limit + 1, 2):
        yield number

print(list(even_numbers(10)))
