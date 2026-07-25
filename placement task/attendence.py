seating = ["Anna", "mini", "","Charu", "", "Devi"]
name = input("Enter student name: ").strip().lower()
present = False
for row in seating:
    if name in [student.lower() for student in row if student]:
        present = True
        break
if present:
    print("Attendance: Present")
else:
    print("Attendance: Absent")
