"""Practice: OCR with EasyOCR
Date sequence: 30 November 2026 (learning-plan order; not a historical commit claim).
"""

import easyocr
reader = easyocr.Reader(["en"], gpu=False)
results = reader.readtext("sample.jpg")
for box, text, confidence in results:
    print(text, round(confidence, 3))
