class Cart:
    def __init__(self):
        self.items = []
    def add_to_cart(self, product, quantity):
        if product.reduce_stock(quantity):
            self.items.append((product, quantity))
            print(f"{quantity} x {product.name} added to cart.")
        else:
           print("Not enough stock available.")

    def display_cart(self):
        if not self.items:
            print("Cart is empty.")
            return

        print("\n========== YOUR CART ==========")

        total = 0

        for product, quantity in self.items:
            amount = product.price * quantity
            total += amount

            print(
                f"{product.name} | "
                f"Quantity: {quantity} | "
                f"Price: ₹{amount}"
            )

        print("-" * 30)
        print(f"Total Amount: ₹{total}")

    def calculate_total(self):
        return sum(
            product.price * quantity
            for product, quantity in self.items
        )

