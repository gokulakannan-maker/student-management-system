
# Student Management System

student_info = {}

options = [
    "Add Student",
    "View All Students",
    "Search Student",
    "Update Student",
    "Delete Student",
    "Exit"
]


# Get a valid integer from the user
def get_integer(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(prompt))

            if minimum is not None and value < minimum:
                print(f"Please enter a value greater than or equal to {minimum}.")
                continue

            if maximum is not None and value > maximum:
                print(f"Please enter a value less than or equal to {maximum}.")
                continue

            return value

        except ValueError:
            print("Invalid input! Please enter a whole number.")


# Get a non-empty name
def get_name():
    while True:
        name = input("Enter Name: ").strip()

        if name:
            return name

        print("Name cannot be empty. Please try again.")


# Add a student
def add_student(std_id, name, age, marks):

    if std_id in student_info:
        print("Student ID already exists!")
        return

    student_info[std_id] = {
        "name": name,
        "age": age,
        "marks": marks
    }

    print("Student added successfully!")


# View all students
def view_all_students():

    if not student_info:
        print("No students available!")
        return

    print("\n" + "-" * 40)
    print("ALL STUDENT DETAILS")
    print("-" * 40)

    for std_id, details in student_info.items():

        print("\nStudent ID:", std_id)
        print("Name:", details["name"])
        print("Age:", details["age"])
        print("Marks:", details["marks"])


# Search for a student
def search_student(std_id):

    if std_id in student_info:

        details = student_info[std_id]

        print("\nStudent found!")
        print("Student ID:", std_id)
        print("Name:", details["name"])
        print("Age:", details["age"])
        print("Marks:", details["marks"])

    else:
        print("Student not found!")


# Update student details
def update_student(std_id, name, age, marks):

    if std_id in student_info:

        student_info[std_id]["name"] = name
        student_info[std_id]["age"] = age
        student_info[std_id]["marks"] = marks

        print("Student details updated successfully!")

    else:
        print("Student not found!")


# Delete a student
def delete_student(std_id):

    if std_id in student_info:

        del student_info[std_id]

        print("Student removed successfully!")

    else:
        print("Student not found!")


# Main program
while True:

    print("\n" + "=" * 40)
    print("       STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)

    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")

    print("=" * 40)

    choice = input("Enter your choice: ").strip()

    if choice == "1":

        print("\nADD STUDENT")
        print("-" * 40)

        std_id = get_integer("Enter Student ID: ", minimum=1)
        name = get_name()
        age = get_integer("Enter Age: ", minimum=1)
        marks = get_integer("Enter Marks (0-100): ", minimum=0, maximum=100)

        add_student(std_id, name, age, marks)

    elif choice == "2":

        view_all_students()

    elif choice == "3":

        print("\nSEARCH STUDENT")
        print("-" * 40)

        std_id = get_integer("Enter Student ID: ", minimum=1)

        search_student(std_id)

    elif choice == "4":

        print("\nUPDATE STUDENT")
        print("-" * 40)

        std_id = get_integer("Enter Student ID: ", minimum=1)

        if std_id in student_info:

            name = get_name()
            age = get_integer("Enter New Age: ", minimum=1)
            marks = get_integer(
                "Enter New Marks (0-100): ",
                minimum=0,
                maximum=100
            )

            update_student(std_id, name, age, marks)

        else:
            print("Student not found!")

    elif choice == "5":

        print("\nDELETE STUDENT")
        print("-" * 40)

        std_id = get_integer("Enter Student ID: ", minimum=1)

        delete_student(std_id)

    elif choice == "6":

        print("\nThank you for using Student Management System!")
        print("System exited successfully.")
        break

    else:

        print("Invalid choice! Please enter a number between 1 and 6.")
