"""Practice: Return multiple values
Date sequence: 21 September 2026 (learning-plan order; not a historical commit claim).
"""

def stats(values):
    return min(values), max(values), sum(values) / len(values)

low, high, average = stats([10, 20, 30, 40])
print(low, high, average)
