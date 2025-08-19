# models.py

class Product:
    def _init_(self, product_id, name, price, stock=0):
        self.id = product_id
        self.name = name
        self.price = price
        self.stock = stock


class LineItem:
    def _init_(self, product, quantity):
        self.product = product
        self.quantity = quantity
        self.total = product.price * quantity


class Transaction:
    def _init_(self, transaction_id, items, total, date):
        self.id = transaction_id
        self.items = items   # list of LineItem
        self.total = total
        self.date = date
