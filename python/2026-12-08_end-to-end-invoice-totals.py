"""Practice: End-to-end invoice totals
Date sequence: 08 December 2026 (learning-plan order; not a historical commit claim).
"""

subtotal = 6600.00
cgst = 594.00
sgst = 594.00
grand_total = subtotal + cgst + sgst
assert round(grand_total, 2) == 7788.00
print(f"Grand total: {grand_total:.2f}")
