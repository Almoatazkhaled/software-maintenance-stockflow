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

def test_supplier_csv(items, tmp_path):
    from inventory import import_supplier_csv
    path = tmp_path / 'supplier.csv'
    path.write_text('item_code,description,units,unit_price\nB2,Mouse,3,2.50\n', encoding='utf-8')
    import_supplier_csv(items, path)
    assert items['B2']['quantity'] == 3
    assert total_value(items) == Decimal('28.50')

@pytest.mark.parametrize('query, expected', [('key', ['A1']), (' A1 ', ['A1']), ('missing', []), ('', ['A1'])])
def test_search(items, query, expected):
    from inventory import search_products
    assert list(search_products(items, query)) == expected

def test_low_stock(items):
    from inventory import low_stock
    assert list(low_stock(items, 2)) == ['A1']
    assert low_stock(items, 1) == {}
