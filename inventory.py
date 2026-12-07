"""StockFlow inventory domain logic."""
from decimal import Decimal, InvalidOperation

def add_product(items, sku, name, quantity, price):
    if type(quantity) is not int or quantity < 0:
        raise ValueError('Invalid quantity')
    if sku in items:
        raise ValueError('SKU already exists')
    items[sku] = {'name': name, 'quantity': quantity, 'price': str(price)}
    return items[sku]

def remove_product(items, sku):
    return items.pop(sku, None) is not None

def total_value(items):
    return sum((Decimal(p['price']) * p['quantity'] for p in items.values()), Decimal('0'))

def import_supplier_csv(items, path):
    """Adapt external supplier headers to the internal inventory format atomically."""
    import csv
    staged = dict(items)
    with open(path, encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        required = {'item_code', 'description', 'units', 'unit_price'}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError('Invalid supplier CSV headers')
        for row in reader:
            try:
                add_product(staged, row['item_code'], row['description'], int(row['units']), row['unit_price'])
            except (TypeError, ValueError) as exc:
                raise ValueError('Invalid supplier row') from exc
    items.update(staged)

def search_products(items, query):
    query = query.strip().casefold()
    return {sku: p for sku, p in items.items() if query in sku.casefold() or query in p['name'].casefold()}

def low_stock(items, threshold=5):
    return {sku: p for sku, p in items.items() if p['quantity'] <= threshold}
