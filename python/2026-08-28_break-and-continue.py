"""Practice: Break and continue
Date sequence: 28 August 2026 (learning-plan order; not a historical commit claim).
"""

for number in range(1, 8):
    if number == 3:
        continue
    if number == 6:
        break
    print(number)
