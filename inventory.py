"""StockFlow inventory domain logic."""
from decimal import Decimal, InvalidOperation

def validate_product(sku, name, quantity, price):
    if not isinstance(sku, str) or not sku.strip() or not isinstance(name, str) or not name.strip():
        raise ValueError('SKU and name cannot be empty')
    if type(quantity) is not int or quantity < 0:
        raise ValueError('Invalid quantity')
    try:
        amount = Decimal(str(price))
        if not amount.is_finite() or amount < 0:
            raise ValueError('Invalid price')
    except (InvalidOperation, TypeError) as exc:
        raise ValueError('Invalid price') from exc
    return sku.strip().upper(), {'name': name.strip(), 'quantity': quantity, 'price': str(amount)}

def add_product(items, sku, name, quantity, price):
    sku, product = validate_product(sku, name, quantity, price)
    if sku in items:
        raise ValueError('SKU already exists')
    items[sku] = product
    return product

def update_product(items, sku, name, quantity, price):
    sku, product = validate_product(sku, name, quantity, price)
    if sku not in items:
        raise ValueError('SKU not found')
    items[sku] = product
    return product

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
