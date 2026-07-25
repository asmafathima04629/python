class FoodDelivery:
    def __init__(self):
        self.username = "customer"
        self.password = "food123"
        self.menu = {"pizza": 450, "burger": 250}
    def login(self, u, p):
        return u == self.username and p == self.password
    def place_order(self, food, qty):
        food = food.lower()
        if food in self.menu:
            return self.menu[food] * qty
        else:
            return None
    def generate_bill(self, u, p, food, qty):
        if self.login(u, p):
            total = self.place_order(food, qty)
            if total:
                print("\nBILL")
                print(f"{food.capitalize()} x{qty} = ₹{total}")
                print("Order Confirmed!")
            else:
                print("Food not available")
        else:
            print("Login Failed")
u = input("Enter Username: ")
p = input("Enter Password: ")
food = input("Enter Food Item: ")
qty = int(input("Enter Quantity: "))

delivery = FoodDelivery()
delivery.generate_bill(u, p, food, qty)
