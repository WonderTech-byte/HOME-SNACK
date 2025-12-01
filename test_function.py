import unittest
import list_construct

class TestFunctionLength(unittest.TestCase):
    def test_if_length_function_exist(self):
        length.lengthOf(2,4,5,6)

    def test_if_largest_of_function_works(self):
        self.assertEqual(length.lengthOf(2,4,5,6,7,8), 6)
