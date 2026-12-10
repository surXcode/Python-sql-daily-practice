"""Practice: Create reusable OCR pipeline function
Date sequence: 06 December 2026 (learning-plan order; not a historical commit claim).
"""

def process_ocr_results(results):
    lines = []
    for box, text, confidence in results:
        lines.append({"text": text, "confidence": float(confidence)})
    return lines

sample = [([], "TAX INVOICE", 0.98)]
print(process_ocr_results(sample))
