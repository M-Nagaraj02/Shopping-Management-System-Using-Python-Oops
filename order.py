class Order:
    order_count = 1000


    def __init__(self, customer, cart):
        Order.order_count += 1
        self.order_id = Order.order_count
        self.customer = customer
        self.cart = cart

    def generate_bill(self):
        print("\n================================")
        print("          SHOPPING BILL           ")
        print("================================\n")

        print(f"Order ID : {self.order_id}")
        print(f"Customer : {self.customer.name}")
        print(f"Phone    : {self.customer.phone}")

        print("--------------------------------")

        for product, quantity in self.cart.items:
            amount = product.price * quantity
            print(
                f"{product.name} x {quantity} = ₹{amount}"
            )

        print("--------------------------------")

        total = self.cart.calculate_total()

        print(f"TOTAL AMOUNT : ₹{total}")
        print("================================")
        print("     Thank You! Visit Again     ")
        print("================================")

