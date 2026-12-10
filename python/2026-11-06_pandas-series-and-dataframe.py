"""Practice: Pandas Series and DataFrame
Date sequence: 06 November 2026 (learning-plan order; not a historical commit claim).
"""

import pandas as pd
df = pd.DataFrame({"name": ["Asha", "Ravi"], "sales": [1200, 900]})
print(df)
print(df["sales"].mean())
