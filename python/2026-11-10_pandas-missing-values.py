"""Practice: Pandas missing values
Date sequence: 10 November 2026 (learning-plan order; not a historical commit claim).
"""

import pandas as pd
df = pd.DataFrame({"name": ["Asha", "Ravi"], "sales": [1200, None]})
df["sales"] = df["sales"].fillna(0)
print(df)
