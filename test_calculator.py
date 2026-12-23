import unittest
from calculator import add


class TestAdd(unittest.TestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-4, -6), -10)

    def test_add_mixed_numbers(self):
        self.assertEqual(add(-3, 7), 4)

    def test_add_floats(self):
        self.assertAlmostEqual(add(1.5, 2.25), 3.75)


if __name__ == "__main__":
    unittest.main()
