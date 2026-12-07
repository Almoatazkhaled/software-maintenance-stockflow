# StockFlow — Software Maintenance and Evolution
Student: Almoataz Bellah Khaled Ashour | Software Engineering
Individual educational project. Python/Tkinter/JSON/PyTest/Git.

## Run (Windows PowerShell)
Open this directory (contains app.py and .git) in VS Code.
```
python app.py
python -m pip install -r requirements.txt
python -m pytest -v
```
The GUI needs only Python with Tkinter. Import `samples/supplier.csv` for sample data. Inventory is saved locally in ignored `inventory.json`.

## Maintenance history
| Release | Change | Evidence |
|---|---|---|
| v1.0 | Baseline add/remove/total | baseline.txt |
| v1.1 | Corrective: reproduce and reject negative quantity | bug-before.txt, bug-after.txt |
| v1.2 | Adaptive: adapt to supplier CSV schema | test_supplier_csv |
| v1.3 | Perfective: search and low stock filtering | test_search, test_low_stock |
| v1.4 | Preventive: central validation shared by add/update, boundary tests | tests/test_inventory.py |
| v1.5 | Intentional merge conflict, resolve title | conflict.txt |
| v2.0 | Desktop interface and persistence | final-tests.txt, gui-smoke.txt |

Git history is a real educational simulation created during preparation, not a claim of independent student work. The repository includes branches and tags. Follow the guide and practice the commands yourself. The final history also contains a reversible title change and revert.

## Requirements / tests
R1 add valid items: test_add, test_normalization. R2 remove: test_remove, test_remove_missing. R3 totals: test_total, test_empty_total. R4 validation: test_duplicate, test_reject_negative_quantity, test_quantity_boundaries, test_invalid_price, test_blank_fields. R5 supplier format: test_supplier_csv, test_import_atomic. R6 search/filter: test_search, test_low_stock. R7 update: test_update, test_update_missing. R8 persistence: test_storage_roundtrip, test_missing_storage.
Normal: add, remove, total. Edge: empty total, missing removal, zero and large quantities, blank query. Exception: duplicate SKU, negative quantity, invalid price and blank fields. Fixture `items` creates fresh state; parametrization covers four search inputs and four invalid prices. Tests use arrange/act/assert. Regression suite runs after changes. Limits: no concurrent writes, no authentication, no exhaustive GUI testing, no automated GitHub run yet. One currency EGP, quantities are nonnegative integers, unique normalized SKU, zero price allowed.
