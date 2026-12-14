import unittest

from marks_analysis import (
    add_student,
    calculate_average,
    calculate_grade,
    calculate_performance,
    calculate_result,
    calculate_total,
    find_student,
    validate_marks,
)


class TestMarksAnalysis(unittest.TestCase):
    def setUp(self):
        self.marks = {
            "Python": 85,
            "Mathematics": 78,
            "English": 90,
            "Computer Science": 75,
            "Data Science": 88,
        }

    def test_total(self):
        self.assertEqual(calculate_total(self.marks), 416)

    def test_average(self):
        self.assertAlmostEqual(calculate_average(self.marks), 83.2)

    def test_grade_boundaries(self):
        cases = [
            (90, "A+"), (89.99, "A"), (80, "A"),
            (79.99, "B"), (70, "B"), (60, "C"),
            (50, "D"), (49.99, "F"), (35, "F"),
        ]
        for average, expected in cases:
            with self.subTest(average=average):
                self.assertEqual(calculate_grade(average), expected)

    def test_pass_when_all_subjects_at_least_35(self):
        self.assertEqual(calculate_result({"Python": 35, "Math": 60}), "PASS")

    def test_fail_when_one_subject_below_35(self):
        self.assertEqual(calculate_result({"Python": 34, "Math": 90}), "FAIL")

    def test_invalid_marks_above_100(self):
        with self.assertRaises(ValueError):
            validate_marks({"Python": 101})

    def test_invalid_negative_marks(self):
        with self.assertRaises(ValueError):
            validate_marks({"Python": -1})

    def test_empty_marks_rejected(self):
        with self.assertRaises(ValueError):
            validate_marks({})

    def test_non_numeric_marks_rejected(self):
        with self.assertRaises(ValueError):
            validate_marks({"Python": "eighty"})

    def test_add_and_find_student(self):
        students = {}
        student = add_student(students, "Asha", "REG101", self.marks)
        self.assertEqual(student["name"], "Asha")
        self.assertEqual(find_student(students, "REG101"), student)

    def test_duplicate_register_number_rejected(self):
        students = {}
        add_student(students, "Asha", "REG101", self.marks)
        with self.assertRaises(ValueError):
            add_student(students, "Ravi", "REG101", self.marks)

    def test_performance_report_values(self):
        report = calculate_performance(self.marks)
        self.assertEqual(report["total"], 416)
        self.assertEqual(report["grade"], "A")
        self.assertEqual(report["result"], "PASS")


if __name__ == "__main__":
    unittest.main()
