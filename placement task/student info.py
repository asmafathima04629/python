class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Marks:", self.marks)
    def result(self):
        if self.marks >= 50:
            print("Result: Pass")
        else:
            print("Result: Fail")
        print()
s1 = Student("Anna", 101, 75)
s2 = Student("Elsa", 102, 45)

s1.display()
s1.result()

s2.display()
s2.result()
