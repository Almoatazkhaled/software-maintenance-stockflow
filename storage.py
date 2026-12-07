import json
from pathlib import Path
from inventory import add_product

def load_inventory(path):
    path = Path(path)
    if not path.exists():
        return {}
    raw = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(raw, dict):
        raise ValueError('Invalid inventory file')
    items = {}
    for sku, product in raw.items():
        add_product(items, sku, product['name'], product['quantity'], product['price'])
    return items

def save_inventory(items, path):
    path = Path(path)
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(items, indent=2, ensure_ascii=False), encoding='utf-8')
    temp.replace(path)
