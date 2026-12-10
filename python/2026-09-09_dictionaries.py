"""Practice: Dictionaries
Date sequence: 09 September 2026 (learning-plan order; not a historical commit claim).
"""

invoice = {"number": "INV-101", "subtotal": 6600, "tax": 1188}
invoice["total"] = invoice["subtotal"] + invoice["tax"]
print(invoice)
