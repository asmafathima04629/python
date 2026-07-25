balance = 50000
while True:
    choice = input("1.Check 2.Deposit 3.Exit: ")
    if choice == '1':
        print("Balance =", balance)
    elif choice == '2':
        Amount = int(input("Deposite: "))
        balance += Amount
        print("Amount", balance)
    elif choice == '3':
        print("Exit")
        break

