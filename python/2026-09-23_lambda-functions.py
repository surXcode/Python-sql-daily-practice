"""Practice: Lambda functions
Date sequence: 23 September 2026 (learning-plan order; not a historical commit claim).
"""

prices = [120, 80, 250]
with_tax = list(map(lambda p: round(p * 1.18, 2), prices))
print(with_tax)
