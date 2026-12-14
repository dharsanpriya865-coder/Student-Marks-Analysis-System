"""Business logic for student marks, grades, results, and reports."""

PASS_MARK = 35
MAX_MARK = 100


def validate_marks(marks):
    """Validate a dictionary of subject marks."""
    if not isinstance(marks, dict) or not marks:
        raise ValueError("At least one subject mark is required.")

    for subject, mark in marks.items():
        if not isinstance(subject, str) or not subject.strip():
            raise ValueError("Subject names must be non-empty strings.")
        if isinstance(mark, bool) or not isinstance(mark, (int, float)):
            raise ValueError(f"Marks for {subject} must be a number.")
        if not 0 <= mark <= MAX_MARK:
            raise ValueError(f"Marks for {subject} must be between 0 and 100.")


def calculate_total(marks):
    """Return the sum of all subject marks."""
    validate_marks(marks)
    return sum(marks.values())


def calculate_average(marks):
    """Return the average mark across all subjects."""
    validate_marks(marks)
    return calculate_total(marks) / len(marks)


def calculate_grade(average):
    """Assign a grade based on the average mark."""
    if not isinstance(average, (int, float)) or isinstance(average, bool):
        raise ValueError("Average must be numeric.")
    if not 0 <= average <= 100:
        raise ValueError("Average must be between 0 and 100.")

    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    return "F"


def calculate_result(marks):
    """A student passes only when every subject mark is at least 35."""
    validate_marks(marks)
    return "PASS" if all(mark >= PASS_MARK for mark in marks.values()) else "FAIL"


def calculate_performance(marks):
    """Return a dictionary containing calculated academic performance."""
    validate_marks(marks)
    total = calculate_total(marks)
    average = calculate_average(marks)
    result = calculate_result(marks)

    return {
        "total": total,
        "maximum_total": len(marks) * MAX_MARK,
        "average": average,
        "grade": calculate_grade(average),
        "result": result,
        "performance": (
            "Excellent" if average >= 90 else
            "Very Good" if average >= 80 else
            "Good" if average >= 70 else
            "Average" if average >= 50 else
            "Needs Improvement"
        ),
    }


def add_student(students, name, register_number, marks):
    """Validate and add a student record to the students dictionary."""
    name = name.strip() if isinstance(name, str) else ""
    register_number = register_number.strip() if isinstance(register_number, str) else ""

    if not name:
        raise ValueError("Student name cannot be empty.")
    if not register_number:
        raise ValueError("Register number cannot be empty.")
    if register_number in students:
        raise ValueError("Register number already exists.")

    validate_marks(marks)
    student = {
        "name": name,
        "register_number": register_number,
        "marks": dict(marks),
        "performance": calculate_performance(marks),
    }
    students[register_number] = student
    return student


def find_student(students, register_number):
    """Find and return a student, or None if not found."""
    return students.get(register_number.strip())


def format_student_report(student):
    """Create a readable text report for one student."""
    performance = student["performance"]
    lines = [
        "\n" + "=" * 48,
        "                 STUDENT REPORT",
        "=" * 48,
        f"Student Name   : {student['name']}",
        f"Register Number: {student['register_number']}",
        "-" * 48,
        "SUBJECT-WISE MARKS",
    ]

    for subject, mark in student["marks"].items():
        status = "PASS" if mark >= PASS_MARK else "FAIL"
        lines.append(f"{subject:<22} {mark:>6g}   {status}")

    lines.extend([
        "-" * 48,
        f"Total Marks    : {performance['total']:g} / {performance['maximum_total']}",
        f"Average        : {performance['average']:.2f}%",
        f"Grade          : {performance['grade']}",
        f"Result         : {performance['result']}",
        f"Performance    : {performance['performance']}",
        "=" * 48,
    ])
    return "\n".join(lines)


def get_all_students_report(students):
    """Return a summary of all students."""
    if not students:
        return "\nNo student records are available."

    lines = [
        "\n" + "=" * 76,
        f"{'NAME':<22}{'REGISTER NO.':<18}{'AVERAGE':>10}{'GRADE':>10}{'RESULT':>12}",
        "=" * 76,
    ]

    for student in students.values():
        performance = student["performance"]
        lines.append(
            f"{student['name']:<22}"
            f"{student['register_number']:<18}"
            f"{performance['average']:>9.2f}%"
            f"{performance['grade']:>10}"
            f"{performance['result']:>12}"
        )

    lines.append("=" * 76)
    return "\n".join(lines)
