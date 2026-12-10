"""Practice: Image dimensions with Pillow
Date sequence: 22 November 2026 (learning-plan order; not a historical commit claim).
"""

from PIL import Image
# Replace sample.jpg with an image in your folder.
with Image.open("sample.jpg") as image:
    print(image.size, image.mode)
