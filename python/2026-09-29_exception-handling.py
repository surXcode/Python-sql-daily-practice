"""Practice: Exception handling
Date sequence: 29 September 2026 (learning-plan order; not a historical commit claim).
"""

try:
    number = int("12x")
except ValueError as error:
    print("Invalid number:", error)
else:
    print(number)
