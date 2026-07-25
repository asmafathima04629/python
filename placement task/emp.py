class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def bonus(self):
        if self.salary >= 50000:
            return self.salary * 0.10
        else:
            return self.salary * 0.05

    def display(self):
        print("Employee ID :", self.emp_id)
        print("Name        :", self.name)
        print("Salary      :", self.salary)
        print("Bonus       :", self.bonus())
e1 = Employee(101, "Asma", 60000)
e2 = Employee(102, "Anna", 45000)
e3 = Employee(103, "Sara", 70000)
e4 = Employee(104, "Jack", 30000)
e5 = Employee(105, "Priya", 50000)

e1.display()
e2.display()
e3.display()
e4.display()
e5.display()
