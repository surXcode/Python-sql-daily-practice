"""Practice: Enumerate and zip
Date sequence: 27 September 2026 (learning-plan order; not a historical commit claim).
"""

names = ["Asha", "Ravi", "Neha"]
marks = [88, 76, 91]
for index, (name, mark) in enumerate(zip(names, marks), start=1):
    print(index, name, mark)
