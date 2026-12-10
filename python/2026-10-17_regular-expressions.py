"""Practice: Regular expressions
Date sequence: 17 October 2026 (learning-plan order; not a historical commit claim).
"""

import re
text = "Invoice No: INV-2026-1042"
match = re.search(r"INV-\d{4}-\d+", text)
print(match.group() if match else "Not found")
