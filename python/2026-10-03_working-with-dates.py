"""Practice: Working with dates
Date sequence: 03 October 2026 (learning-plan order; not a historical commit claim).
"""

from datetime import date, timedelta
invoice_date = date(2026, 8, 31)
due_date = invoice_date + timedelta(days=15)
print(invoice_date, due_date)
