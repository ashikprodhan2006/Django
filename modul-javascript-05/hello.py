class Customer:
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address
        self.cart = Order()


    def pay_bill(self):
        total = self.cart.total_price()
        print(f"Total bill: {total}")
        self.cart.clear()


    def view_menu(self, restaurant):
        restaurant.menu.show_menu()


    def add_to_cart(self, restaurant, item_name, quantity):
        item = restaurant.menu.find_item(item_name)
        if item:
            if quantity > item['quantity']:
                print("Item quantity exceeded")
            else:
                self.cart.add_item(item_name, item['price'], quantity)
                restaurant.menu.update_item_quantity(item_name, -quantity)
                print(f"{quantity} {item_name}(s) added to cart")
        else:
            print("Item not found")


    def view_cart(self):
        print("********** View Cart ************")
        print("Name\tPrice\tQuantity")
        for item_name, details in self.cart.items.items():
            print(f"{item_name}\t{details['price']}\t{details['quantity']}")
        print(f"Total price: {self.cart.total_price()}")




class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menu = Menu()




class Menu:
    def __init__(self):
        self.items = {}


    def add_item(self, name, price, quantity):
        self.items[name] = {'price': price, 'quantity': quantity}


    def find_item(self, name):
        return self.items.get(name)


    def update_item_quantity(self, name, quantity_change):
        if name in self.items:
            self.items[name]['quantity'] += quantity_change
            if self.items[name]['quantity'] <= 0:
                del self.items[name]


    def show_menu(self):
        print("********** Menu ************")
        print("Name\tPrice\tQuantity")
        for name, details in self.items.items():
            print(f"{name}\t{details['price']}\t{details['quantity']}")




class Order:
    def __init__(self):
        self.items = {}


    def add_item(self, name, price, quantity):
        if name in self.items:
            self.items[name]['quantity'] += quantity
        else:
            self.items[name] = {'price': price, 'quantity': quantity}


    def total_price(self):
        return sum(details['price'] * details['quantity'] for details in self.items.values())


    def clear(self):
        self.items = {}




def customer_menu():
    name = input("Enter your name: ")
    # email = input("Enter your email: ")
    phone = input("Enter your phone: ")
    # address = input("Enter your address: ")
    customer = Customer(name=name, phone=phone)


    while True:
        print(f"\nWelcome, {customer.name}")
        print("1. View menu")
        print("2. Add item to cart")
        print("3. View cart")
        print("4. Pay bill")
        print("5. Exit")
        choice = int(input("Enter your choice: "))


        if choice == 1:
            customer.view_menu(mamar_hotel)
        elif choice == 2:
            item_name = input("Enter item name: ")
            item_quantity = int(input("Enter quantity: "))
            customer.add_to_cart(mamar_hotel, item_name, item_quantity)
        elif choice == 3:
            customer.view_cart()
        elif choice == 4:
            customer.pay_bill()
        elif choice == 5:
            break
        else:
            print("Invalid choice. Please try again.")




# Setup restaurant
mamar_hotel = Restaurant("Mamar Hotel")
mamar_hotel.menu.add_item("Pizza", 10, 20)
mamar_hotel.menu.add_item("Burger", 7, 15)
mamar_hotel.menu.add_item("Soda", 2, 50)
mamar_hotel.menu.add_item("Coffee", 3, 30)


# Main program
while True:
    print("\n************************** Welcome **************************")
    print("1. Customer")
    print("2. Exit")
    choice = int(input("Enter your choice: "))


    if choice == 1:
        customer_menu()
    elif choice == 2:
        break
    else:
        print("Invalid choice. Please try again.")



