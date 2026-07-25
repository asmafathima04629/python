class Movie:
    def book(self):
        self.id = input("Enter Movie ID: ")
        self.name = input("Enter Movie Name: ")
        self.price = int(input("Enter Ticket Price: "))
        self.tickets = int(input("Enter Number of Tickets: "))

        self.total = self.price * self.tickets
        print("Total Bill =", self.total)

        file = open("movie.txt", "w")
        file.write("Movie ID: " + self.id + "\n")
        file.write("Movie Name: " + self.name + "\n")
        file.write("Ticket Price: " + str(self.price) + "\n")
        file.write("Tickets: " + str(self.tickets) + "\n")
        file.write("Total Bill: " + str(self.total))
        file.close()

    def view(self):
        try:
            file = open("movie.txt", "r")
            print(file.read())
            file.close()
        except FileNotFoundError:
            print("File not found!")

    def display(self):
        while True:
            print("\n1. Book Ticket")
            print("2. View Booking")
            print("3. Exit")

            ch = int(input("Enter choice: "))

            if ch == 1:
                self.book()
            elif ch == 2:
                self.view()
            elif ch == 3:
                print("Program Ended")
                break
            else:
                print("Invalid Choice")

obj = Movie()
obj.display()
