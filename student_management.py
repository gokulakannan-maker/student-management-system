student_info = {}

options = [
    "Add Student",
    "View All Students",
    "Search Student",
    "Update Student",
    "Delete Student",
    "Exit"
]


def add_student(std_id, name, age, marks):
    if std_id not in student_info:
        student_info[std_id] = {
            "name": name,
            "age": age,
            "marks": marks
        }
        print("Student added successfully!")
    else:
        print("Student ID already exists!")


def view_all_students():
    if not student_info:
        print("No students available!")
        return

    for std_id, details in student_info.items():
        print("\nID:", std_id)
        print("Name:", details["name"])
        print("Age:", details["age"])
        print("Marks:", details["marks"])


def search_student(std_id):
    if std_id in student_info:
        details = student_info[std_id]
        print("\nStudent found!")
        print("ID:", std_id)
        print("Name:", details["name"])
        print("Age:", details["age"])
        print("Marks:", details["marks"])
    else:
        print("Student not found!")


def update_student(std_id, name, age, marks):
    if std_id in student_info:
        student_info[std_id]["name"] = name
        student_info[std_id]["age"] = age
        student_info[std_id]["marks"] = marks
        print("Student details updated successfully!")
    else:
        print("Student not found!")


def delete_student(std_id):
    if std_id in student_info:
        del student_info[std_id]
        print("Student removed successfully!")
    else:
        print("Student not found!")


while True:
    print("\n" + "=" * 40)
    print("STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)

    for i, option in enumerate(options):
        print(i + 1, ".", option)

    choice = input("\nEnter your choice: ")

    try:
        choice = int(choice)

        if choice == 1:
            std_id = int(input("Enter Student ID: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            marks = int(input("Enter Marks: "))
            add_student(std_id, name, age, marks)

        elif choice == 2:
            view_all_students()

        elif choice == 3:
            std_id = int(input("Enter Student ID: "))
            search_student(std_id)

        elif choice == 4:
            std_id = int(input("Enter Student ID: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            marks = int(input("Enter Marks: "))
            update_student(std_id, name, age, marks)

        elif choice == 5:
            std_id = int(input("Enter Student ID: "))
            delete_student(std_id)

        elif choice == 6:
            print("System exited successfully!")
            break

        else:
            print("Please enter a choice between 1 and 6!")

    except ValueError:
        print("Please enter valid numeric input!")
