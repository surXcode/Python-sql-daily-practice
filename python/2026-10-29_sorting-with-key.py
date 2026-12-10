"""Practice: Sorting with key
Date sequence: 29 October 2026 (learning-plan order; not a historical commit claim).
"""

employees = [{"name": "Asha", "salary": 42000}, {"name": "Ravi", "salary": 38000}]
print(sorted(employees, key=lambda row: row["salary"], reverse=True))
