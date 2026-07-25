
class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance
    def deposit(self, amt):
        if amt > 0:
            self.__balance += amt;
            print(f"Deposited Rs{amt}")
        else:
           print("Invalid deposit!")
    def withdraw(self, amt):
        if amt > 0 and amt <= self.__balance:
            self.__balance -= amt; print(f"Withdrew Rs{amt}")
        else:
            print("Invalid or insufficient balance!")
    def get_balance(self):
        print(f"Balance: Rs{self.__balance}")
def main():
    acc = BankAccount(100)
    while True:
        c = input("\n1.Deposit 2.Withdraw 3.Balance 4.Exit: ")
        if c=="1":
            acc.deposit(float(input("Amount: ")))
        elif c=="2":
            acc.withdraw(float(input("Amount: ")))
        elif c=="3":
            acc.get_balance()
        elif c=="4":
            break
        else:
            print("Invalid choice!")
if __name__ == "__main__":
    main()