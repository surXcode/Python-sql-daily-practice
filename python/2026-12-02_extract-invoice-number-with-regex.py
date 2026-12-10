"""Practice: Extract invoice number with regex
Date sequence: 02 December 2026 (learning-plan order; not a historical commit claim).
"""

import re
ocr_text = "TAX INVOICE\nInvoice No: NOS/2026/1042"
match = re.search(r"Invoice\s*No\s*:?\s*([A-Z0-9/-]+)", ocr_text, re.I)
print(match.group(1) if match else "Not found")
