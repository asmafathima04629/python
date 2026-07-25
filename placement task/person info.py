class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display_person(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
class Doctor(Person):
    def __init__(self, name, age, depart):
        super().__init__(name, age)
        self.depart = depart
    def doctor_info(self):
        print(f"Department: {self.depart}")
class Patient(Person):
    def __init__(self, name, age, disease):
        super().__init__(name, age)
        self.disease = disease
    def patient_info(self):
        print(f"Disease: {self.disease}")
class MedicalIntern(Doctor, Patient):
    def __init__(self, name, age, depart, disease, intern_id):
        Person.__init__(self, name, age)
        self.depart = depart
        self.disease = disease
        self.intern_id = intern_id
    def intern_info(self):
        self.display_person()
        self.doctor_info()
        self.patient_info()
        print(f"Intern ID: {self.intern_id}")
if __name__ == "__main__":
    name_in = input("Enter Name: ")
    age_in = int(input("Enter Age: "))
    depart_in = input("Enter Department: ")
    disease_in = input("Enter Disease: ")
    intern_id_in = input("Enter Intern ID: ")
    print("\nMedical Intern Details")
    intern = MedicalIntern(name_in, age_in, depart_in, disease_in, intern_id_in)
    intern.intern_info()
