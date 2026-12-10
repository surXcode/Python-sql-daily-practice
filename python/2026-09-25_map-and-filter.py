"""Practice: Map and filter
Date sequence: 25 September 2026 (learning-plan order; not a historical commit claim).
"""

values = [12, 5, 18, 7, 24, 9]
print(list(map(lambda x: x * 2, values)))
print(list(filter(lambda x: x >= 10, values)))
