import unittest
from src.tax_calculator import CapitalGainsCalculator

class TestCapitalGainsCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = CapitalGainsCalculator()

    def test_case_1(self):
        ops = [
            {"operation": "buy", "unit-cost": 10.00, "quantity": 100},
            {"operation": "sell", "unit-cost": 15.00, "quantity": 50},
            {"operation": "sell", "unit-cost": 15.00, "quantity": 50}
        ]
        expected = [{"tax": 0.0}, {"tax": 0.0}, {"tax": 0.0}]
        result = self.calculator.process_operations(ops)
        self.assertEqual(result, expected)

    def test_case_2(self):
        ops = [
            {"operation": "buy", "unit-cost": 10.00, "quantity": 10000},
            {"operation": "sell", "unit-cost": 20.00, "quantity": 5000},
            {"operation": "sell", "unit-cost": 5.00, "quantity": 5000}
        ]
        expected = [{"tax": 0.0}, {"tax": 10000.0}, {"tax": 0.0}]
        result = self.calculator.process_operations(ops)
        self.assertEqual(result, expected)

if __name__ == "__main__":
    unittest.main()
