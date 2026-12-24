from storage import load_students, save_students


def get_grade(msg):
    while True:
        try:
            grade = float(input(msg))
            if 0 <= grade <= 100:
                return grade
            print("Enter a grade between 0 and 100.")
        except ValueError:
            print("Invalid number, try again.")


def add_student(students):
    name = input("Student name: ").strip()
    if not name:
        print("Name can't be empty.")
        return

    grade = get_grade("Grade (0-100): ")
    students.append({"name": name, "grade": grade})
    save_students(students)
    print(f"Added {name}.")


def show_students(students):
    if not students:
        print("No students yet.")
        return

    print("\n--- Students ---")
    for i, s in enumerate(students, start=1):
        print(f"{i}. {s['name']} - {s['grade']}")
    avg = sum(s["grade"] for s in students) / len(students)
    print(f"Average grade: {avg:.2f}\n")


def search_student(students):
    query = input("Search name: ").strip().lower()
    matches = [s for s in students if query in s["name"].lower()]
    if not matches:
        print("No matching student found.")
        return

    for s in matches:
        print(f"- {s['name']}: {s['grade']}")


def sort_by_grade(students):
    if not students:
        print("No students to sort.")
        return

    sorted_list = sorted(students, key=lambda s: s["grade"], reverse=True)
    print("\n--- Ranked by Grade ---")
    for i, s in enumerate(sorted_list, start=1):
        print(f"{i}. {s['name']} - {s['grade']}")
    print()


def delete_student(students):
    show_students(students)
    if not students:
        return

    try:
        idx = int(input("Enter student number to delete: ")) - 1
        if 0 <= idx < len(students):
            removed = students.pop(idx)
            save_students(students)
            print(f"Deleted {removed['name']}.")
        else:
            print("Number out of range.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    students = load_students()

    while True:
        print("\n1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Sort by grade")
        print("5. Delete student")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            sort_by_grade(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
