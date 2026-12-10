"""Practice: File reading
Date sequence: 11 October 2026 (learning-plan order; not a historical commit claim).
"""

from pathlib import Path
path = Path("practice_notes.txt")
if path.exists():
    print(path.read_text(encoding="utf-8"))
