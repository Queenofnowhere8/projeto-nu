import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

import pytest
from tax_calculator import CapitalGainsCalculator

@pytest.fixture
def calculator():
    return CapitalGainsCalculator()

def test_case_1(calculator):
    ops = [
        {"operation": "buy", "unit-cost": 10.00, "quantity": 100},
        {"operation": "sell", "unit-cost": 15.00, "quantity": 50},
        {"operation": "sell", "unit-cost": 15.00, "quantity": 50}
    ]
    expected = [0.00, 0.00, 0.00]
    result = calculator.process_operations(ops)

    assert len(result) == len(expected)
    for res, exp in zip(result, expected):
        assert round(res["tax"], 2) == round(exp, 2)

def test_case_2(calculator):
    ops = [
        {"operation": "buy", "unit-cost": 10.00, "quantity": 10000},
        {"operation": "sell", "unit-cost": 20.00, "quantity": 5000},
        {"operation": "sell", "unit-cost": 5.00, "quantity": 5000}
    ]
    expected = [0.00, 10000.00, 0.00]
    result = calculator.process_operations(ops)

    assert len(result) == len(expected)
    for res, exp in zip(result, expected):
        assert round(res["tax"], 2) == round(exp, 2)
