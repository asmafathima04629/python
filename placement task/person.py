class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name, "| Age:", self.age)


class Student(Person):
    def __init__(self, name, age, roll_no, course):
        super().__init__(name, age)
        self.roll_no = roll_no
        self.course = course

    def display_student(self):
        print("Roll No:", self.roll_no, "| Course:", self.course)


s = Student("Alice", 20, "101", "CS")
s.display_person()
s.display_student()
