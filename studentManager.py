students = []

def add_student():
    name = input("Enter student name: ")
    grade = int(input("Enter student grade: "))

    if grade < 0 or grade > 100:
        print("Invalid grade! Must be between 0 and 100.")
        return

    student = {
        "name": name,
        "grade": grade
    }

    students.append(student)
    print("Student added successfully!")

def show_students():
    if len(students) == 0:
        print("No students found.")
        return

    for i in range(len(students)):
        print(f"{i+1} - {students[i]['name']} ({students[i]['grade']})")

# حذف طالب
def delete_student():
    if len(students) == 0:
        print("No students to delete.")
        return

    show_students()
    num = int(input("Enter student number to delete: "))

    if num < 1 or num > len(students):
        print("Invalid number.")
        return

    students.pop(num - 1)
    print("Student deleted.")

def average_grade():
    if len(students) == 0:
        print("No students available.")
        return

    total = 0
    for student in students:
        total += student["grade"]

    avg = total / len(students)
    print("Average =", avg)

# القائمة الرئيسية
while True:
    print("\n--- Student Manager ---")
    print("1. Add student")
    print("2. Show students")
    print("3. Delete student")
    print("4. Average grade")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_students()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        average_grade()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")