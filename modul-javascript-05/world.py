






class Customer:
    def __init__(self, name, email, address):
        self.name = name
        self.email = email
        self.address = address
        self.balance = balance
        self.past_orders = []


    def views_menu(self, menu):
        if not menu:
            print("The menu is empty, Please check back later")
            return
        print("\n---- Restaurant Menu ----");
        for item, price in menu.items():
            print(f"{item} : $${price}");
        print("-------------------------------------")


    def places_order(self, menu, items):
        if not menu:
            print("The menu is empty, Unable to place an order")
            return


        total_cost = 0
        for item in items:
            if item in menu:
                total_cost += menu[item]


        if self.balance >= total_cost:
            self.balance -= total_cost
            self.past_orders.append(items)
            print("Order placed successfully!")
        else:
            print("Insufficient balance. Please add to your account.")


    def check_balance(self):
        print(f"Available balance: $${self.balance}")


    def view_past_orders(self):
        if not self.past_orders:
            print("No past orders found.")
            return


        print("Past Orders:")
        for i in range(len(self.past_orders)):
            order = self.past_orders[i]
            print(f"{i + 1}. {', '.join(order)}")


    def add_funds(self, amount):
        self.balance += amount
        print(f"$${amount} added to your account, New balance: $${self.balance}")




class Admin:
    def __init__(self):
        self.menu = {}
        self.customers = {}


    def add_menu_item(self, item, price):
        self.menu[item] = price
        print(f"{item} added to the menu at $${price}")


    def remove_menu_item(self, item):
        if item in self.menu:
            del self.menu[item]
            print(f"{item} removed from the menu")
        else:
            print(f"{item} not found in the menu")


    def update_menu_item(self, item, new_price):
        if item in self.menu:
            self.menu[item] = new_price
            print(f"{item} updated to $${new_price}")
        else:
            print(f"{item} not found in the menu")


    def add_customer(self, name, email, address):
        if email in self.customers:
            print("Customer with this email already exists")
        else:
            self.customers[email] = Customer(name, email, address)
            print(f"Customer {name} added successfully")


    def view_customers(self):
        if not self.customers:
            print("No customers found.")
            return


        print("Registered Customers:")
        for email, customer in self.customers.items():
            print(f"Name: {customer.name}, Email: {email}, Address: {customer.address}")


    def remove_customer(self, email):
        if email in self.customers:
            del self.customers[email]
            print("Customer remove successfully")
        else:
            print("Customer not found")




class Restaurant:
    def __init__(self):
        self.admin = Admin()


    def show_menu(self):
        if not self.admin.menu:
            print("The menu is empty")
        else:
            print("\n---- Restaurant Menu ----")
            for item, price in self.admin.menu.items():
                print(f"{item} : $${price}")
            print("--------------------------------")


    def add_menu_item(self, item, price):
        self.admin.add_menu_item(item, price)


    def remove_menu_item(self, item):
        self.admin.remove_menu_item(item)


    def check_customer_details(self, email):
        if email in self.admin.customers:
            customer = self.admin.customers[email]
            print(f"Name: {customer.name}, Email: {email}, Address: {customer.address}, Balance: ${customer.balance}")
        else:
            print("Customer not found.")


    def menu(self):
        while True:
            print("\n---- Restaurant Management System ----")
            print("1. Admin Login")
            print("2. Customer Login")
            print("3. Exit")
            choice = input("Select a option: ")


            if choice == "1":
                admin_name = input("Enter a Admin Name: ")
                print(f"\nWelcome Admin {admin_name}")
                while True:
                    print("\n---- Admin Menu ----")
                    print("1. Create Customer Account")
                    print("2. Remove Customer Account")
                    print("3. View All Customers")
                    print("4. Manage Restaurant Menu")
                    print("5. Exit")
                    admin_choice = input("Select a option: ")


                    if admin_choice == "1":
                        name = input("Enter name: ")
                        email = input("Enter email: ")
                        address = input("Enter address: ")
                        self.admin.add_customer(name, email, address)
                    elif admin_choice == "2":
                        email = input("Enter a customer email: ")
                        self.admin.remove_customer(email)
                    elif admin_choice == "3":
                        self.admin.view_customers()
                    elif admin_choice == "4":
                        while True:
                            print("\n---- Manage Menu ----")
                            print("1. Add Menu Item")
                            print("2. Remove Menu Item")
                            print("3. View Menu")
                            print("4. Exit")
                            menu_choice = input("Select a option: ")
                            if menu_choice == "1":
                                item = input("Enter a item name: ")
                                price = float(input("Enter a item price: "))
                                self.admin.add_menu_item(item, price)
                            elif menu_choice == "2":
                                item = input("Enter a item name: ")
                                self.admin.remove_menu_item(item)
                            elif menu_choice == "3":
                                self.show_menu()
                            elif menu_choice == "4":
                                break
                            else:
                                print("Invalid choice, Please try again")
                    elif admin_choice == "5":
                        print("Exiting Admin Menu...")
                        break
                    else:
                        print("Invalid choice, Please try again.")


            elif choice == "2":
                username = input("Enter a Customer and Username: ")
                if username in [customer.name for customer in self.admin.customers.values()]:
                    while True:
                        print(f"\n---- {username} Menu ----")
                        print("1. View Restaurant Menu")
                        print("2. View Balance")
                        print("3. Add Balance")
                        print("4. Place Order")
                        print("5. View Past Orders")
                        print("6. Exit")
                        user_choice = input("Select a option: ")


                        customer = next(c for c in self.admin.customers.values() if c.name == username)
                        if user_choice == "1":
                            customer.view_menu(self.admin.menu)
                        elif user_choice == "2":
                            customer.check_balance()
                        elif user_choice == "3":
                            amount = float(input("Enter a amount to add: "))
                            customer.add_funds(amount)
                        elif user_choice == "4":
                            items = input("Enter a items to order (comma-separated): ").split(",")
                            customer.places_order(self.admin.menu, [item.strip() for item in items])
                        elif user_choice == "5":
                            customer.view_past_orders()
                        elif user_choice == "6":
                            print("Exiting Customer Menu...")
                            break
                        else:
                            print("Invalid choice, Please try again")
                else:
                    print("Customer is a not found")


            elif choice == "3":
                print("Exiting Goodbye!")
                break
            else:
                print("Invalid choice, Please try again")




restaurant = Restaurant()
restaurant.menu()

