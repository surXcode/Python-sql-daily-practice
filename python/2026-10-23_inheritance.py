"""Practice: Inheritance
Date sequence: 23 October 2026 (learning-plan order; not a historical commit claim).
"""

class Document:
    def __init__(self, filename):
        self.filename = filename

class InvoiceDocument(Document):
    def category(self):
        return "Invoice"

file = InvoiceDocument("bill.pdf")
print(file.filename, file.category())
