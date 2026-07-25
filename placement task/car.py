class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def show(self):
        print("brand:", self.brand)
        print("color:", self.color)

brand = input("Enter brand: ")
color = input("Enter
color: ")

C1 = Car(brand , color)
C1.show()
