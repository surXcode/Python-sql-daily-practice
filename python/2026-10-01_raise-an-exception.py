"""Practice: Raise an exception
Date sequence: 01 October 2026 (learning-plan order; not a historical commit claim).
"""

def validate_amount(amount):
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    return amount

print(validate_amount(250))
