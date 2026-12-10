"""Practice: Thresholding for OCR
Date sequence: 28 November 2026 (learning-plan order; not a historical commit claim).
"""

import cv2
image = cv2.imread("gray_sample.jpg", cv2.IMREAD_GRAYSCALE)
if image is not None:
    _, binary = cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    cv2.imwrite("binary_sample.jpg", binary)
