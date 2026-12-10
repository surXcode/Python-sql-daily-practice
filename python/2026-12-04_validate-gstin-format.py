"""Practice: Validate GSTIN format
Date sequence: 04 December 2026 (learning-plan order; not a historical commit claim).
"""

import re
gstin = "27ABCDE1234F1Z5"
pattern = r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]$"
print(bool(re.fullmatch(pattern, gstin)))
