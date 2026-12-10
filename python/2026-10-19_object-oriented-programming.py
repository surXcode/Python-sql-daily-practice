"""Practice: Object-oriented programming
Date sequence: 19 October 2026 (learning-plan order; not a historical commit claim).
"""

class Invoice:
    def __init__(self, number, total):
        self.number = number
        self.total = total

invoice = Invoice("INV-106", 7788)
print(invoice.number, invoice.total)
