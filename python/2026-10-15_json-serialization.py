"""Practice: JSON serialization
Date sequence: 15 October 2026 (learning-plan order; not a historical commit claim).
"""

import json
invoice = {"invoice_no": "INV-105", "total": 7788}
text = json.dumps(invoice, indent=2)
print(text)
print(json.loads(text)["total"])
