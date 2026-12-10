"""Practice: OpenCV image loading
Date sequence: 24 November 2026 (learning-plan order; not a historical commit claim).
"""

import cv2
image = cv2.imread("sample.jpg")
if image is None:
    print("Image not found or unsupported")
else:
    print("Width:", image.shape[1], "Height:", image.shape[0])
