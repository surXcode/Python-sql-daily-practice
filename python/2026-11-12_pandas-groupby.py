"""Practice: Pandas groupby
Date sequence: 12 November 2026 (learning-plan order; not a historical commit claim).
"""

import pandas as pd
df = pd.DataFrame({"team": ["A", "A", "B"], "sales": [100, 150, 200]})
print(df.groupby("team")["sales"].sum())
