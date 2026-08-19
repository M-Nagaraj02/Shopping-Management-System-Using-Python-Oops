# 🛒 Shopping Management System Using Python OOP

A console-based **Shopping Management System** developed using **Python and Object-Oriented Programming (OOP)** principles. The system provides separate functionalities for administrators and customers, including product management, inventory updates, shopping cart operations, checkout, and bill generation.

## 📌 Features

### 👨‍💼 Admin

* Secure admin login
* Display available products
* Add new products
* Update product stock
* Logout functionality

The admin menu provides product display, product addition, and stock management options.

### 🛍️ Product Management

* Store product ID, name, price, and available stock
* Display product details
* Reduce stock automatically when products are added to the cart
* Prevent purchases when sufficient stock is unavailable

The product module manages product information and validates available stock before reducing the quantity.

### 👤 Customer Management

* Capture customer name and phone number
* Create customer details for shopping
* Display customer information

### 🛒 Shopping Cart

* Add products to cart
* Validate product quantity
* Display cart items
* Calculate total purchase amount
* Automatically reduce product stock when adding items

The cart calculates each item's amount using product price × quantity and maintains the overall cart total.

### 📦 Order & Billing

* Generate unique order IDs
* Display customer and order details
* Generate shopping bill
* Calculate total amount automatically
* Display purchased products with quantities and prices

The order module generates the bill from the customer's cart and calculates the final total.

## 🛠️ Technologies Used

* **Python**
* **Object-Oriented Programming (OOP)**
* Python Classes & Objects
* Lists
* Functions
* Exception Handling
* `getpass` Module

## 📂 Project Structure

```text
Shopping-Management-System/
│
├── main.py
├── admin.py
├── product.py
├── customer.py
├── cart.py
├── order.py
└── README.md
```

## 🧩 OOP Concepts Used

The project is organized into separate classes:

| Class      | Responsibility                                      |
| ---------- | --------------------------------------------------- |
| `Admin`    | Handles admin authentication and product management |
| `Product`  | Manages product details and stock                   |
| `Customer` | Stores customer information                         |
| `Cart`     | Manages selected products and calculates totals     |
| `Order`    | Generates order details and shopping bills          |

## ⚙️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/M-Nagaraj02/Shopping-Management-System.git
```

### 2. Navigate to the project directory

```bash
cd Shopping-Management-System
```

### 3. Run the application

```bash
python main.py
```

## 🖥️ Main Menu

```text
========== MAIN MENU ==========
1. Admin Login
2. Customer Shopping
3. Exit
```

The application provides two main workflows: **Admin Login** for product and stock management, and **Customer Shopping** for browsing products, adding items to the cart, and checkout.

## 👨‍💼 Admin Menu

```text
========== ADMIN MENU ==========
1. Display Products
2. Add Product
3. Update Stock
4. Logout
```

## 🛍️ Customer Menu

```text
========== CUSTOMER MENU ==========
1. Display Products
2. Add Product to Cart
3. View Cart
4. Checkout
5. Exit
```

The customer can browse products, add products to the cart, view the cart, and complete checkout.

## 💳 Billing

The system generates a shopping bill containing:

* Order ID
* Customer name
* Phone number
* Purchased products
* Quantity
* Individual item amount
* Total amount

The total is calculated from the products stored in the cart.

## 🎯 Project Objective

The objective of this project is to demonstrate the practical implementation of **Python Object-Oriented Programming** by building a simple shopping system with modular product, customer, cart, order, and admin management.

## 🚀 Future Enhancements

* Database integration using MySQL or SQLite
* GUI using Tkinter
* User registration and authentication
* Persistent product and customer data
* Payment gateway integration
* Order history
* Product search and filtering
* Discount and coupon management
* Invoice generation as PDF

## 👨‍💻 Author

**Nagaraj M**

GitHub: https://github.com/M-Nagaraj02
