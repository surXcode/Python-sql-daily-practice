"""Practice: File writing
Date sequence: 09 October 2026 (learning-plan order; not a historical commit claim).
"""

from pathlib import Path
path = Path("practice_notes.txt")
path.write_text("Python file handling practice", encoding="utf-8")
print("Saved:", path.resolve())
