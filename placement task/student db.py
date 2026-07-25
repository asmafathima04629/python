std_db=[]
std_db.append([451, "arun", "Cse", "D"])
std_db.append([672, "anna", "Mech", "H"])
std_db.append([873, "alia", "Ece", "H"])
std_db.append([874, "Das", "Civil", "D"])
std_db.append([765, "Kabir", "Btech", "D"])
std_db.append([656, "Gupta", "Cse", "H"])

for student in std_db:
    print(f"Reg No: {student[0]} | Name: {student[1]} | Dept: {student[2]} | D/H: {student[3]}")
