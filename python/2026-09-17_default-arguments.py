"""Practice: Default arguments
Date sequence: 17 September 2026 (learning-plan order; not a historical commit claim).
"""

def greet(name, language="English"):
    return f"Hello {name} ({language})"

print(greet("Suraj"))
print(greet("Amit", "Hindi"))
