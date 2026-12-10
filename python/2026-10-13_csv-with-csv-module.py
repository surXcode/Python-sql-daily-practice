"""Practice: CSV with csv module
Date sequence: 13 October 2026 (learning-plan order; not a historical commit claim).
"""

import csv
rows = [{"name": "Asha", "score": 88}, {"name": "Ravi", "score": 76}]
with open("scores.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows(rows)
