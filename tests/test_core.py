import pytest
from decimal import Decimal
from src.core.logic import add_numbers

def test_add_integers():
    assert add_numbers([1, 2, 3]) == Decimal("6")

def test_add_floats():
    assert add_numbers([1.1, 2.2]) == Decimal("3.300000000000000266453525910") # Float precision issues are expected if input is float, but Decimal conversion handles it best effort.
    # Better to test with strings for exact decimal precision
    assert add_numbers(["1.1", "2.2"]) == Decimal("3.3")

def test_add_mixed_types():
    assert add_numbers([1, "2.5", 3.0]) == Decimal("6.5")

def test_invalid_input():
    with pytest.raises(ValueError):
        add_numbers([1, "invalid"])

def test_empty_list():
    assert add_numbers([]) == Decimal("0")
