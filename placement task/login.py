class Login:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def check_login(self, user, pwd):
        return user == self.username and pwd == self.password


class OTP:
    def __init__(self, otp="1234"):
        self.otp = otp

    def verify_otp(self, entered_otp):
        return entered_otp == self.otp


class Bank(Login, OTP):
    def __init__(self, username, password):
        Login.__init__(self, username, password)
        OTP.__init__(self)
        self.balance = 5000

    def dashboard(self):
        while True:
            print("\n1. Check Balance  2. Transfer Money  3. Exit")
            choice = input("Choose option: ")
            if choice == "1":
                print("Balance:", self.balance)
            elif choice == "2":
                amount = float(input("Enter amount: "))
                if amount <= self.balance:
                    self.balance -= amount
                    print("Transferred:", amount)
                else:
                    print("Not enough balance")
            elif choice == "3":
                print("Goodbye!")
                break

user = Bank("admin", "pass123")
if user.check_login("admin", "pass123") and user.verify_otp("1234"):
    print("Login + OTP successful")
    user.dashboard()
else:
    print("Login failed")
