class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def display_vehicle(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
class Car(Vehicle):
    def __init__(self, brand, model, fuel_type, sitting_capacity):
        super().__init__(brand, model)
        self.fuel_type = fuel_type
        self.sitting_capacity = sitting_capacity
    def display_car(self):
        self.display_vehicle()
        print(f"Fuel Type: {self.fuel_type}")
        print(f"Sitting Capacity: {self.sitting_capacity}")
my_car = Car("Toyota", "Camry", "Petrol", 5)
my_car.display_car()
