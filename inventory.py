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
