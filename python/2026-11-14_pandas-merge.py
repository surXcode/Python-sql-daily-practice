"""Practice: Pandas merge
Date sequence: 14 November 2026 (learning-plan order; not a historical commit claim).
"""

import pandas as pd
people = pd.DataFrame({"id": [1, 2], "name": ["Asha", "Ravi"]})
scores = pd.DataFrame({"id": [1, 2], "score": [88, 76]})
print(people.merge(scores, on="id"))
