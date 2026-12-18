import json
import os

FILE_NAME = "students.json"


def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read the student data file. Starting with an empty list.")
    return {}


def save_students(students):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=4)


def get_grade(prompt):
    try:
        grade = float(input(prompt))
        if 0 <= grade <= 20:
            return grade
        print("Grade must be between 0 and 20.")
    except ValueError:
        print("Invalid grade. Please enter a number.")
    return None


def main():
    students = load_students()

    while True:
        print("\n===== Student Manager =====")
        print("1. Add student")
        print("2. Show students")
        print("3. Search student")
        print("4. Update grade")
        print("5. Delete student")
        print("6. Calculate average grade")
        print("7. Sort students by grade")
        print("8. Show top student")
        print("9. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip()
            if not name:
                print("Name cannot be empty.")
                continue
            if any(existing.lower() == name.lower() for existing in students):
                print("This student already exists.")
                continue

            grade = get_grade("Enter student grade: ")
            if grade is not None:
                students[name] = grade
                save_students(students)
                print("Student added!")

        elif choice == "2":
            if not students:
                print("No students found.")
            else:
                for name, grade in students.items():
                    print(f"Name: {name} | Grade: {grade:g}")

        elif choice == "3":
            name = input("Enter student name: ").strip()
            match = next((key for key in students if key.lower() == name.lower()), None)
            if match:
                print(f"Grade: {students[match]:g}")
            else:
                print("Student not found.")

        elif choice == "4":
            name = input("Enter student name: ").strip()
            match = next((key for key in students if key.lower() == name.lower()), None)
            if not match:
                print("Student not found.")
                continue
            grade = get_grade("Enter new grade: ")
            if grade is not None:
                students[match] = grade
                save_students(students)
                print("Grade updated!")

        elif choice == "5":
            name = input("Enter student name: ").strip()
            match = next((key for key in students if key.lower() == name.lower()), None)
            if match:
                del students[match]
                save_students(students)
                print("Student deleted!")
            else:
                print("Student not found.")

        elif choice == "6":
            if not students:
                print("No students found.")
            else:
                average = sum(students.values()) / len(students)
                print(f"Average grade: {average:.2f}")

        elif choice == "7":
            if not students:
                print("No students found.")
            else:
                for name, grade in sorted(students.items(), key=lambda item: item[1], reverse=True):
                    print(f"Name: {name} | Grade: {grade:g}")

        elif choice == "8":
            if not students:
                print("No students found.")
            else:
                top_name = max(students, key=students.get)
                print(f"Top student: {top_name}")
                print(f"Grade: {students[top_name]:g}")

        elif choice == "9":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1 to 9.")


if __name__ == "__main__":
    main()
