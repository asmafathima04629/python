class BankAccount:
    def __init__(self, account_no, name):
        self.account_no = account_no
        self.name = name
    def display_account(self):
        print(f"Account No: {self.account_no}, Name: {self.name}")
class SavingAccount(BankAccount):
    def __init__(self, account_no, name, balance):
        super().__init__(account_no, name)
        self.balance = balance
    def display_balance(self):
        print(f"Current Balance: {self.balance}")
class OnlineBanking(SavingAccount):
    def check_balance(self):
        print(f"Available Balance: {self.balance}")
acc = OnlineBanking("12345", "Jane Doe", 5000)
acc.display_account()
acc.display_balance()
acc.check_balance()

