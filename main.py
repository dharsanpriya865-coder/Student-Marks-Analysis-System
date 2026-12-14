"""Command-line interface for the Student Marks Analysis System."""

from marks_analysis import (
    add_student,
    calculate_performance,
    find_student,
    format_student_report,
    get_all_students_report,
    validate_marks,
)

SUBJECTS = ["Python", "Mathematics", "English", "Computer Science", "Data Science"]


def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def read_marks():
    marks = {}
    print("\nEnter marks from 0 to 100.")
    for subject in SUBJECTS:
        while True:
            raw_value = input(f"{subject}: ").strip()
            try:
                mark = float(raw_value)
                validate_marks({subject: mark})
                marks[subject] = mark
                break
            except ValueError as error:
                print(f"Invalid input: {error}")
    return marks


def main():
    """Run the menu-driven student marks application."""
    students = {}

    while True:
        print("\n" + "=" * 48)
        print("          STUDENT MARKS ANALYSIS SYSTEM")
        print("=" * 48)
        print("1. Add Student")
        print("2. View Student Report")
        print("3. View All Students")
        print("4. Search Student")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            name = read_non_empty("Student name: ")
            register_number = read_non_empty("Register number: ")
            if register_number in students:
                print("A student with this register number already exists.")
                continue

            marks = read_marks()
            try:
                student = add_student(students, name, register_number, marks)
                print("\nStudent record added successfully.")
                print(format_student_report(student))
            except ValueError as error:
                print(f"Unable to add student: {error}")

        elif choice == "2":
            register_number = read_non_empty("Enter register number: ")
            student = find_student(students, register_number)
            if student:
                print(format_student_report(student))
            else:
                print("Student not found.")

        elif choice == "3":
            print(get_all_students_report(students))

        elif choice == "4":
            register_number = read_non_empty("Enter register number to search: ")
            student = find_student(students, register_number)
            if student:
                print("\nStudent found.")
                print(format_student_report(student))
            else:
                print("Student not found.")

        elif choice == "5":
            print("Thank you for using Student Marks Analysis System.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
