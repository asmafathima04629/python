class Employee:
    def __init__(self, emp_id, name, dept, salary):
        self.emp_id = emp_id
        self.name = name
        self.dept = dept
        self.salary = salary
    def display(self):
        print("\nEmployee ID:", self.emp_id)
        print("Employee Name:", self.name)
        print("Department:", self.dept)
        print("Salary:", self.salary)
employees = []
n = int(input("Enter number of employees: "))
for i in range(n):
    print("\nEnter details of Employee", i + 1)
    emp_id = input("Employee ID: ")
    name = input("Employee Name: ")
    dept = input("Department Name: ")
    salary = float(input("Salary: "))
    emp = Employee(emp_id, name, dept, salary)
    employees.append(emp)
print("\nEmployee Details")
for emp in employees:
    emp.display()
