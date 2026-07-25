class User:
    def __init__(self, name, email):
        self.name, self.email = name, email
    def display_user(self):
        print(f"Name: {self.name}, Email: {self.email}")
class Student(User):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.course = None
    def enroll(self, course):
        self.course = course
        print(f"Enrolled in: {course}")
    def display(self):
        self.display_user()
        print(f"Course: {self.course or 'None'}")
class Instructor(User):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.course = None
    def create(self, course):
        self.course = course
        print(f"Course created: {course}")
    def display(self):
        self.display_user()
        print(f"Course: {self.course or 'None'}")
if __name__ == "__main__":
    s = Student("Alice Smith", "alice@gmail.com")
    s.enroll("Python Programming")
    s.display()
    print("\n" + "="*30 + "\n")
    i = Instructor("Dr. john", "john@gmail.com")
    i.create("Data Structures & Algorithms")
    i.display()
