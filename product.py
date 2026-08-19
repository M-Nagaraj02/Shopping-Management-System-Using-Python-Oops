class Product:

    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_product(self):
        print(f"Product ID      : {self.product_id}")
        print(f"Product Name    : {self.name}")
        print(f"Price           : ₹{self.price}")
        print(f"Available Stock : {self.quantity}")
        print("-" * 35)

    def reduce_stock(self, quantity):

        if quantity <= self.quantity:
            self.quantity -= quantity
            return True

        return False

        