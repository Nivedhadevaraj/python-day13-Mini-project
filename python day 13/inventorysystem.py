# Parent Class
class Store:
    def __init__(self):
        self.total_earnings = 0

    def update_stock(self, product, quantity):
        """This method can be overridden by subclasses"""
        pass
class Inventory(Store):
    def __init__(self):
        super().__init__()
        self.__products = {}  
    def add_product(self, name, price, quantity):
        self.__products[name] = {"price": price, "quantity": quantity}
        print(f"Product '{name}' added successfully!")
    def update_stock(self, product, quantity):
        """Overridden method: updates quantity and earnings after purchase"""
        if product in self.__products:
            if self.__products[product]["quantity"] >= quantity:
                self.__products[product]["quantity"] -= quantity
                total_price = self.__products[product]["price"] * quantity
                self.total_earnings += total_price
                print(f"Purchased {quantity} x {product} for ₹{total_price}")
            else:
                print("Not enough stock available!")
        else:
            print("Product not found!")
    def show_stock(self):
        print("\n--- Available Stock ---")
        for name, details in self.__products.items():
            print(f"{name} - ₹{details['price']} | Qty: {details['quantity']}")
    def show_earnings(self):
        print(f"\nTotal Earnings: ₹{self.total_earnings}")


# ---------- MAIN PROGRAM ----------
store = Inventory()

while True:
    print("\n1. Add Product")
    print("2. Purchase Product")
    print("3. Show Stock")
    print("4. Show Total Earnings")
    print("5. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        n = input("Product name: ")
        p = float(input("Price: "))
        q = int(input("Quantity: "))
        store.add_product(n, p, q)
    elif choice == "2":
        n = input("Product name: ")
        q = int(input("Quantity to purchase: "))
        store.update_stock(n, q)
    elif choice == "3":
        store.show_stock()
    elif choice == "4":
        store.show_earnings()
    elif choice == "5":
        print("Exiting... Thank you for using Inventory System!")
        break
    else:
        print("Invalid choice!")
