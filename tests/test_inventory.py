from decimal import Decimal
import pytest
from inventory import add_product, remove_product, total_value

@pytest.fixture
def items():
    data = {}
    add_product(data, 'A1', 'Keyboard', 2, '10.50')
    return data

def test_add(items):
    add_product(items, 'B2', 'Mouse', 3, '2')
    assert items['B2']['quantity'] == 3

def test_remove(items):
    assert remove_product(items, 'A1') is True
    assert items == {}

def test_total(items):
    assert total_value(items) == Decimal('21.00')

def test_empty_total():
    assert total_value({}) == 0

def test_remove_missing(items):
    assert remove_product(items, 'X') is False

def test_duplicate(items):
    with pytest.raises(ValueError, match='already exists'):
        add_product(items, 'A1', 'Other', 1, '1')

@pytest.mark.parametrize('quantity', [-1, -100])
def test_reject_negative_quantity(items, quantity):
    with pytest.raises(ValueError, match='quantity'):
        add_product(items, 'B2', 'Mouse', quantity, '2')
