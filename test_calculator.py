import unittest
from Calculator import calculator 

class TestCalculator(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculator(2, 3, "+"), 5)

    def test_subtraction(self):
        self.assertEqual(calculator(5, 3, "-"), 2)
    
    def test_multiplication(self):
        self.assertEqual(calculator(4, 3, "*"), 12)

    def test_division(self):
        self.assertEqual(calculator(10, 2, "/"), 5)

    def test_division(self):
        self.assertEqual(calculator(5, 2, "**"), 25)
    
    def test_invalid_operation(self):
        self.assertEqual(calculator(2, 3, "^"), "Incorrect operation sign")
if __name__ == "__main__":
    unittest.main()