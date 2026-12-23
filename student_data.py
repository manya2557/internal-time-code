# Student Management System

students = []

def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    age = int(input("Enter student age: "))
    marks = float(input("Enter student marks: "))

    student = {
        "Name": name,
        "Roll Number": roll_no,
        "Age": age,
        "Marks": marks
    }

    students.append(student)
    print("\nStudent added successfully!")

def display_students():
    if len(students) == 0:
        print("\nNo student records found.")
    else:
        print("\n------ STUDENT DETAILS ------")

        for student in students:
            print("Name:", student["Name"])
            print("Roll Number:", student["Roll Number"])
            print("Age:", student["Age"])
            print("Marks:", student["Marks"])
            print("-----------------------------")

def search_student():
    roll = input("Enter roll number to search: ")

    for student in students:
        if student["Roll Number"] == roll:
            print("\nStudent Found!")
            print("Name:", student["Name"])
            print("Age:", student["Age"])
            print("Marks:", student["Marks"])
            return

    print("\nStudent not found!")

def calculate_result():
    roll = input("Enter roll number: ")

    for student in students:
        if student["Roll Number"] == roll:
            marks = student["Marks"]

            if marks >= 90:
                grade = "A+"
            elif marks >= 80:
                grade = "A"
            elif marks >= 70:
                grade = "B"
            elif marks >= 60:
                grade = "C"
            elif marks >= 40:
                grade = "D"
            else:
                grade = "Fail"

            print("\nStudent Name:", student["Name"])
            print("Total Marks:", marks)
            print("Grade:", grade)
            return

    print("\nStudent not found!")

def delete_student():
    roll = input("Enter roll number to delete: ")

    for student in students:
        if student["Roll Number"] == roll:
            students.remove(student)
            print("\nStudent record deleted successfully!")
            return

    print("\nStudent not found!")

# Main Program

while True:
    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Calculate Grade")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        calculate_result()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("\nThank you for using Student Management System!")
        break

    else:
        print("\nInvalid choice! Please try again.")