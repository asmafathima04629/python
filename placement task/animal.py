class Animal:
    def eat(self):
        print("animal is eating")

class Cat(Animal):
    def sleep(self):
        print("Cat is sleeping")
if __name__ == "__main__":
    my_cat = Cat()
    my_cat.eat()
    my_cat.sleep()

