"""Practice: Basic unit testing
Date sequence: 02 November 2026 (learning-plan order; not a historical commit claim).
"""

import unittest

def add(a, b):
    return a + b

class TestMath(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

if __name__ == "__main__":
    unittest.main()
