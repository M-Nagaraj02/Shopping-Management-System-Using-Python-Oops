class Admin:

    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, username, password):
        if username == self.username and password == self.password:
            return True
        return False

    def display_admin_menu(self):
        print("\n========== ADMIN MENU ==========")
        print("1. Display Products")
        print("2. Add Product")
        print("3. Update Stock")
        print("4. Logout")