"""Practice: Grayscale preprocessing
Date sequence: 26 November 2026 (learning-plan order; not a historical commit claim).
"""

import cv2
image = cv2.imread("sample.jpg")
if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imwrite("gray_sample.jpg", gray)
