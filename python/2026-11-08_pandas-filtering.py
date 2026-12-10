"""Practice: Pandas filtering
Date sequence: 08 November 2026 (learning-plan order; not a historical commit claim).
"""

import pandas as pd
df = pd.DataFrame({"name": ["Asha", "Ravi", "Neha"], "sales": [1200, 700, 1500]})
print(df[df["sales"] >= 1000])
