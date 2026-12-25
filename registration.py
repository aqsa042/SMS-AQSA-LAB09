
def register_student(name, roll_number):
    if not name.strip():
        print("Error: Student name cannot be empty.")
        return

    if not roll_number.strip():
        print("Error: Roll number cannot be empty.")
        return

    print("Student Registration")
    print("Name:", name)
    print("Roll Number:", roll_number)


register_student("Ali", "CS-101")
