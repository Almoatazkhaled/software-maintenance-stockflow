import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path
from inventory import add_product, update_product, remove_product, total_value, search_products, low_stock, import_supplier_csv
from storage import load_inventory, save_inventory
from settings import APP_TITLE

class StockFlow(tk.Tk):
    def __init__(self, path=None):
        super().__init__()
        self.path = Path(path) if path else Path(__file__).with_name('inventory.json')
        self.title(APP_TITLE)
        self.geometry('1050x650')
        self.minsize(850, 560)
        self.configure(bg='#eef2f7')
        try:
            self.items = load_inventory(self.path)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            messagebox.showerror('Load failed', str(exc)); self.destroy(); raise
        style = ttk.Style(self); style.theme_use('clam')
        style.configure('Treeview', rowheight=30, font=('Segoe UI', 10))
        style.configure('Treeview.Heading', font=('Segoe UI', 10, 'bold'))
        style.configure('TButton', padding=7)
        header = tk.Frame(self, bg='#17324d', padx=24, pady=18); header.pack(fill='x')
        tk.Label(header, text='StockFlow  /  Inventory Manager', bg='#17324d', fg='white', font=('Segoe UI', 20, 'bold')).pack(anchor='w')
        tk.Label(header, text='Software Maintenance and Evolution  •  v2.0', bg='#17324d', fg='#c4d8ed', font=('Segoe UI', 10)).pack(anchor='w')
        self.stats = tk.Label(self, bg='#eef2f7', fg='#17324d', font=('Segoe UI', 14, 'bold'), pady=15); self.stats.pack(fill='x')
        body = ttk.Frame(self, padding=15); body.pack(fill='both', expand=True)
        form = ttk.LabelFrame(body, text='Product details', padding=12); form.pack(side='left', fill='y', padx=(0,15))
        self.fields = {}
        for label in ('SKU', 'Name', 'Quantity', 'Price (EGP)'):
            ttk.Label(form, text=label).pack(anchor='w', pady=(8,2))
            var = tk.StringVar(); self.fields[label] = var; ttk.Entry(form, textvariable=var, width=25).pack(fill='x')
        for text, command in [('Add product', self.add), ('Update product', self.update_item), ('Remove product', self.remove), ('Clear fields', self.clear), ('Import supplier CSV', self.import_csv)]:
            ttk.Button(form, text=text, command=command).pack(fill='x', pady=(7,0))
        panel = ttk.Frame(body); panel.pack(side='left', fill='both', expand=True)
        filters = ttk.Frame(panel); filters.pack(fill='x', pady=(0,10))
        ttk.Label(filters, text='Search:').pack(side='left'); self.query = tk.StringVar(); self.query.trace_add('write', lambda *_: self.refresh())
        ttk.Entry(filters, textvariable=self.query).pack(side='left', fill='x', expand=True, padx=8)
        self.only_low = tk.BooleanVar(); ttk.Checkbutton(filters, text='Low stock (≤5)', variable=self.only_low, command=self.refresh).pack(side='right')
        self.tree = ttk.Treeview(panel, columns=('sku','name','qty','price'), show='headings', selectmode='browse')
        for col, title, width in [('sku','SKU',100),('name','Product',210),('qty','Quantity',85),('price','Price (EGP)',100)]:
            self.tree.heading(col, text=title); self.tree.column(col, width=width, minwidth=65)
        scroll = ttk.Scrollbar(panel, orient='vertical', command=self.tree.yview); self.tree.configure(yscrollcommand=scroll.set); scroll.pack(side='right', fill='y'); self.tree.pack(fill='both', expand=True)
        self.tree.tag_configure('low', foreground='#a44c10'); self.tree.bind('<<TreeviewSelect>>', self.select)
        self.status = tk.StringVar(value='Ready'); ttk.Label(self, textvariable=self.status, padding=10).pack(fill='x'); self.refresh()
    def values(self):
        sku, name, qty, price = (v.get() for v in self.fields.values())
        return sku, name, int(qty), price
    def change(self, action, message):
        staged = dict(self.items)
        try:
            action(staged); save_inventory(staged, self.path)
        except (ValueError, OSError, TypeError, KeyError) as exc:
            self.status.set('Error: ' + str(exc)); messagebox.showerror('Operation failed', str(exc)); return
        self.items = staged; self.refresh(); self.status.set(message); self.clear()
    def add(self): self.change(lambda items: add_product(items, *self.values()), 'Product added')
    def update_item(self): self.change(lambda items: update_product(items, *self.values()), 'Product updated')
    def remove(self):
        sku = self.fields['SKU'].get().strip().upper()
        if sku not in self.items:
            messagebox.showerror('Remove failed', 'SKU not found'); return
        if messagebox.askyesno('Confirm', f'Remove {sku}?'):
            self.change(lambda items: remove_product(items, sku), 'Product removed')
    def import_csv(self):
        path = filedialog.askopenfilename(filetypes=[('CSV files','*.csv')]);
        if path: self.change(lambda items: import_supplier_csv(items, path), 'Supplier data imported')
    def clear(self):
        for var in self.fields.values(): var.set('')
    def select(self, event=None):
        selected = self.tree.selection()
        if selected:
            for var, value in zip(self.fields.values(), self.tree.item(selected[0], 'values')): var.set(value)
    def refresh(self):
        self.tree.delete(*self.tree.get_children())
        visible = search_products(self.items, self.query.get())
        if self.only_low.get(): visible = low_stock(visible)
        for sku, p in sorted(visible.items()):
            self.tree.insert('', 'end', values=(sku,p['name'],p['quantity'],p['price']), tags=('low',) if p['quantity'] <= 5 else ())
        self.stats.config(text=f'Products: {len(self.items)}     |     Units: {sum(p["quantity"] for p in self.items.values())}     |     Low stock: {len(low_stock(self.items))}     |     Value: {total_value(self.items):,.2f} EGP')

if __name__ == '__main__':
    StockFlow().mainloop()
