def add_student():
    with open("students.txt", "a") as file:
        roll = input("Enter roll number: ")
        name = input("Enter student name: ")
        dept = input("Enter department: ")
        file.write(f"{roll},{name},{dept}\n")
    print("Student added successfully!\n")


def view_students():
    try:
        with open("students.txt", "r") as file:
            students = file.readlines()

        if not students:
            print("No student records found.\n")
            return

        print("\n--- Student List ---")
        for student in students:
            roll, name, dept = student.strip().split(",")
            print(f"Roll: {roll} | Name: {name} | Dept: {dept}")
        print()
    except FileNotFoundError:
        print("No data file found.\n")


def delete_student():
    roll_no = input("Enter roll number to delete: ")

    with open("students.txt", "r") as file:
        students = file.readlines()

    with open("students.txt", "w") as file:
        found = False
        for student in students:
            if not student.startswith(roll_no + ","):
                file.write(student)
            else:
                found = True

    if found:
        print("Student deleted successfully!\n")
    else:
        print("Student not found.\n")


def menu():
    while True:
        print("==== Student Management System ====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Try again.\n")


menu()
