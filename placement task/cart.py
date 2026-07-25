cart = {}
while True:
    print("\n1.Add  2.View  3.Remove  4.Total  5.Exit")
    choice = input("Choose (1-5): ")
    if choice == "1":
        name = input("Item name: ")
        cart[name] = float(input("Item price: "))
    elif choice == "2":
        print("Your cart:", cart)
    elif choice == "3":
        cart.pop(input("Item to remove: "),None)
    elif choice == "4":
        print("Total bill:", sum(cart.values()))
    elif choice == "5":
        print("Exit")
        break
