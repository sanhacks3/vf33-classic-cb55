import unittest

from stats import average


class AverageTest(unittest.TestCase):
    def test_empty_list_returns_zero(self):
        self.assertEqual(average([]), 0)

    def test_single_item(self):
        self.assertEqual(average([5]), 5)

    def test_multiple_items(self):
        self.assertEqual(average([1, 2, 3, 4]), 2.5)

    def test_negative_items(self):
        self.assertEqual(average([-2, 2, -4, 4]), 0)


if __name__ == "__main__":
    unittest.main()
