"""Practice: Searching in data
Date sequence: 31 October 2026 (learning-plan order; not a historical commit claim).
"""

invoices = [{"no": "A1", "total": 500}, {"no": "A2", "total": 900}]
result = next((row for row in invoices if row["no"] == "A2"), None)
print(result)
