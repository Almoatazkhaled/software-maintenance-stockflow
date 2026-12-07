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

@pytest.mark.parametrize('quantity', [0, 1, 1000000])
def test_quantity_boundaries(quantity):
    assert add_product({}, 'A', 'Item', quantity, 0)['quantity'] == quantity

@pytest.mark.parametrize('price', ['-1', 'NaN', 'Infinity', 'abc'])
def test_invalid_price(price):
    with pytest.raises(ValueError, match='price'):
        add_product({}, 'A', 'Item', 1, price)

@pytest.mark.parametrize('sku,name', [('', 'X'), (' ', 'X'), ('A', ''), ('A', '  ')])
def test_blank_fields(sku, name):
    with pytest.raises(ValueError, match='empty'):
        add_product({}, sku, name, 1, 2)

def test_update(items):
    from inventory import update_product
    update_product(items, 'A1', 'Keyboard', 5, '2')
    assert total_value(items) == Decimal('10')

def test_normalization():
    data = {}
    add_product(data, ' a1 ', ' Keyboard ', 1, '2')
    assert data['A1']['name'] == 'Keyboard'

def test_import_atomic(items, tmp_path):
    from inventory import import_supplier_csv
    path = tmp_path / 'bad.csv'
    path.write_text('item_code,description,units,unit_price\nB2,Mouse,3,2\nC3,Bad,-1,2\n')
    with pytest.raises(ValueError, match='supplier row'):
        import_supplier_csv(items, path)
    assert list(items) == ['A1']

def test_storage_roundtrip(items, tmp_path):
    from storage import load_inventory, save_inventory
    path = tmp_path / 'data.json'
    save_inventory(items, path)
    assert load_inventory(path) == items

def test_missing_storage(tmp_path):
    from storage import load_inventory
    assert load_inventory(tmp_path / 'missing.json') == {}

def test_update_missing():
    from inventory import update_product
    with pytest.raises(ValueError, match='not found'):
        update_product({}, 'A', 'Item', 1, 2)
