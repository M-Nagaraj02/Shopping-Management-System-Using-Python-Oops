from product import Product
from customer import Customer
from cart import Cart
from order import Order
from admin import Admin
from getpass import getpass


# ==========================================
# PRODUCTS
# ==========================================

products = [
    Product(1, "Laptop", 55000, 5),
    Product(2, "Mobile Phone", 25000, 10),
    Product(3, "Headphones", 2000, 15),
    Product(4, "Keyboard", 1200, 20),
    Product(5, "Mouse", 700, 25)
]


# ==========================================
# ADMIN
# ==========================================

admin = Admin("Sri", "0502")


# ==========================================
# DISPLAY PRODUCTS
# ==========================================

def display_products():

    print("\n====== AVAILABLE PRODUCTS ======")

    if not products:
        print("No products available.")
        return

    for product in products:
        product.display_product()


# ==========================================
# ADMIN MENU
# ==========================================

def admin_menu():

    while True:

        admin.display_admin_menu()

        choice = input("Enter your choice: ")

        # Display Products
        if choice == "1":

            display_products()

        # Add Product
        elif choice == "2":

            try:

                product_id = int(input("Enter Product ID: "))
                name = input("Enter Product Name: ")
                price = float(input("Enter Product Price: ₹"))
                quantity = int(input("Enter Product Quantity: "))

                duplicate = False

                for product in products:

                    if product.product_id == product_id:
                        duplicate = True
                        break

                if duplicate:

                    print("Product ID already exists.")

                elif price <= 0:

                    print("Price must be greater than zero.")

                elif quantity < 0:

                    print("Quantity cannot be negative.")

                else:

                    new_product = Product(
                        product_id,
                        name,
                        price,
                        quantity
                    )

                    products.append(new_product)

                    print("Product added successfully!")

            except ValueError:

                print("Please enter valid values.")

        # Update Stock
        elif choice == "3":

            try:

                product_id = int(
                    input("Enter Product ID: ")
                )

                new_stock = int(
                    input("Enter New Stock Quantity: ")
                )

                found = False

                for product in products:

                    if product.product_id == product_id:

                        found = True

                        if new_stock >= 0:

                            product.quantity = new_stock

                            print(
                                "Stock updated successfully!"
                            )

                        else:

                            print(
                                "Stock cannot be negative."
                            )

                        break

                if not found:

                    print("Product not found.")

            except ValueError:

                print("Please enter valid numbers.")

        # Logout
        elif choice == "4":

            print("Admin logged out successfully.")
            break

        else:

            print("Invalid choice. Please try again.")


# ==========================================
# CUSTOMER MENU
# ==========================================

def customer_menu():

    print("\n========== CUSTOMER DETAILS ==========")

    name = input("Enter customer name: ")
    phone = input("Enter phone number: ")

    customer = Customer(
        1,
        name,
        phone
    )

    cart = Cart()

    while True:

        print("\n========== CUSTOMER MENU ==========")
        print("1. Display Products")
        print("2. Add Product to Cart")
        print("3. View Cart")
        print("4. Checkout")
        print("5. Exit")

        choice = input("Enter your choice: ")

        # Display Products
        if choice == "1":

            display_products()

        # Add Product
        elif choice == "2":

            try:

                product_id = int(
                    input("Enter Product ID: ")
                )

                quantity = int(
                    input("Enter Quantity: ")
                )

                if quantity <= 0:

                    print(
                        "Quantity must be greater than zero."
                    )

                    continue

                found = False

                for product in products:

                    if product.product_id == product_id:

                        found = True

                        cart.add_to_cart(
                            product,
                            quantity
                        )

                        break

                if not found:

                    print("Product not found.")

            except ValueError:

                print("Please enter valid numbers.")

        # View Cart
        elif choice == "3":

            cart.display_cart()

        # Checkout
        elif choice == "4":

            if not cart.items:

                print("Your cart is empty.")

            else:

                order = Order(
                    customer,
                    cart
                )

                order.generate_bill()

                print(
                    "Order placed successfully!"
                )

                break

        # Exit
        elif choice == "5":

            print(
                "Thank you for visiting!"
            )

            break

        else:

            print(
                "Invalid choice. Please try again."
            )


# ==========================================
# MAIN PROGRAM
# ==========================================

print("=" * 40)
print("      SHOPPING MANAGEMENT SYSTEM")
print("=" * 40)


while True:

    print("\n========== MAIN MENU ==========")
    print("1. Admin Login")
    print("2. Customer Shopping")
    print("3. Exit")

    choice = input("Enter your choice: ")

    # ======================================
    # ADMIN LOGIN
    # ======================================

    if choice == "1":

        print("\n========== ADMIN LOGIN ==========")

        username = input("Enter username: ")

        # Password will be hidden
        password = getpass("Enter password: ")

        if admin.login(username, password):

            print("\nLogin successful!")

            admin_menu()

        else:

            print("\nInvalid username or password.")

    # ======================================
    # CUSTOMER
    # ======================================

    elif choice == "2":

        customer_menu()

    # ======================================
    # EXIT
    # ======================================

    elif choice == "3":

        print("\nThank you for using")
        print("Shopping Management System!")

        break

    else:

        print(
            "\nInvalid choice. Please try again."
        )