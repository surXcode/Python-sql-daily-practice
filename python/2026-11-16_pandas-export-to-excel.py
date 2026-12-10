"""Practice: Pandas export to Excel
Date sequence: 16 November 2026 (learning-plan order; not a historical commit claim).
"""

import pandas as pd
df = pd.DataFrame({"invoice": ["A1", "A2"], "total": [500, 900]})
df.to_excel("invoice_summary.xlsx", index=False)
