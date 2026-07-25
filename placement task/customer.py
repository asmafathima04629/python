class Customer:
    def __init__(self, name, ph):
        self.name = name
        self.ph = ph
    def display_customer(self):
        print(f"Customer Name: {self.name}\nPhone number: {self.ph}")
class Order(Customer):
    def __init__(self, name, ph, product_name, quantity, price):
        super().__init__(name, ph)
        self.product_name = product_name
        self.quantity = quantity
        self.price = price
    def calculate_total(self):
        return self.quantity * self.price
class Payment(Order):
    def __init__(self, name, ph, product_name, quantity, price):
        super().__init__(name, ph, product_name, quantity, price)
        self.total = self.calculate_total()
    def make_payment(self):
        print("Payment Successful!" if self.total > 0 else "Invalid Payment!")
name = input("Name: ")
ph = input("Ph: ")
product_name = input("Product Name: ")
quantity = int(input("Quantity: "))
price = float(input("Price: "))
pay = Payment(name, ph, product_name, quantity, price)
print(f"Total bill for {product_name} is Rs.{pay.total}")
pay.make_payment()
